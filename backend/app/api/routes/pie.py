from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.pie import AssignmentCreate, CompanyFeatures, ScoreResponse, VolunteerCreate
from app.services.ml_service import bundle
from app.services.explain_service import explain_score
from app.services.recommendation_service import (
    executive_metrics,
    industry_value_heatmap,
    load_feature_dataset,
    monthly_heatmap,
    top_targets,
)
from app.services.volunteer_service import assign_company, create_volunteer, dashboard_stats, list_volunteers

router = APIRouter()


@router.post("/score", response_model=ScoreResponse)
def score_company(payload: CompanyFeatures):
    prediction = bundle.predict(payload)
    month_map = {
        1: "January", 2: "February", 3: "March", 4: "April", 5: "May", 6: "June",
        7: "July", 8: "August", 9: "September", 10: "October", 11: "November", 12: "December",
    }
    preferred = month_map[payload.preferred_contact_month]
    q = f"Q{((payload.preferred_contact_month - 1) // 3) + 1}"
    best_week = "Week 2" if prediction["outreach_timing_score"] > 70 else "Week 3"
    reasoning = [
        f"Funding activity contributes +{round(payload.funding_rounds * 1.8, 1)}",
        f"Industry overlap contributes +{round(payload.industry_overlap_score * 20, 1)}",
        f"Response history impact {round((payload.response_history - 0.5) * 15, 1)}",
    ]
    return ScoreResponse(
        company_name=payload.company_name,
        partnership_score=prediction["partnership_score"],
        conversion_probability=prediction["conversion_probability"],
        expected_sponsorship_value=prediction["expected_sponsorship_value"],
        outreach_timing_score=prediction["outreach_timing_score"],
        best_month_window=f"Contact in {preferred}",
        best_quarter=q,
        best_week=best_week,
        reasoning=reasoning,
    )


@router.get("/recommendations")
def recommendations(limit: int = 20):
    return {"items": top_targets(limit)}


@router.get("/dashboard/executive")
def executive_dashboard():
    return executive_metrics()


@router.get("/dashboard/heatmaps")
def heatmaps():
    return {
        "month_vs_conversion": monthly_heatmap(),
        "industry_vs_value": industry_value_heatmap(),
    }

@router.get("/companies/{company_name}")
def company_detail(company_name: str):
    df = load_feature_dataset()
    row = df[df["company_name"] == company_name]
    if row.empty:
        return {"error": "Company not found"}
    return row.iloc[0].to_dict()

@router.get("/companies")
def companies(search: str = "", limit: int = 100):
    df = load_feature_dataset()
    names = df["company_name"].dropna().astype(str)
    if search:
        names = names[names.str.contains(search, case=False, regex=False)]
    items = names.head(max(1, min(limit, 500))).tolist()
    return {"items": items}


@router.post("/explain")
def explain(payload: CompanyFeatures):
    return {"top_factors": explain_score(payload)}


@router.post("/volunteers")
def create_volunteer_endpoint(payload: VolunteerCreate, db: Session = Depends(get_db)):
    v = create_volunteer(db, payload)
    return {"id": v.id, "name": v.name}


@router.post("/volunteers/assign")
def assign_company_endpoint(payload: AssignmentCreate, db: Session = Depends(get_db)):
    a = assign_company(db, payload)
    return {"id": a.id, "company_name": a.company_name, "status": a.status}


@router.get("/volunteers/analytics")
def volunteer_analytics(db: Session = Depends(get_db)):
    return dashboard_stats(db)


@router.get("/volunteers")
def volunteers(db: Session = Depends(get_db)):
    items = list_volunteers(db)
    return {"items": [{"id": v.id, "name": v.name} for v in items]}
