from __future__ import annotations

from collections import defaultdict
from pathlib import Path

import pandas as pd

from app.schemas.pie import RecommendationItem


def load_feature_dataset() -> pd.DataFrame:
    path = Path(__file__).resolve().parents[3] / "ml" / "data" / "synthetic_companies.csv"
    return pd.read_csv(path)


def top_targets(limit: int = 20) -> list[RecommendationItem]:
    df = load_feature_dataset()
    scored = df.sort_values(["partnership_score", "conversion_probability"], ascending=False).head(limit)
    items: list[RecommendationItem] = []
    for _, row in scored.iterrows():
        reason = []
        if row["industry_overlap_score"] > 0.75:
            reason.append("strong audience overlap")
        if row["funding_rounds"] >= 3:
            reason.append("recent funding momentum")
        if row["hiring_activity"] > 0.7:
            reason.append("hiring surge")
        if row["marketing_spend_season"] == 1:
            reason.append("active marketing season")
        reason_text = " + ".join(reason) if reason else "balanced growth and engagement profile"
        items.append(
            RecommendationItem(
                company_name=row["company_name"],
                partnership_score=round(float(row["partnership_score"]), 2),
                expected_sponsorship_value=round(float(row["expected_sponsorship_value"]), 2),
                conversion_probability=round(float(row["conversion_probability"]), 2),
                best_contact_window=row["best_contact_window"],
                reasoning=reason_text,
            )
        )
    return items


def monthly_heatmap() -> list[dict[str, float | str]]:
    df = load_feature_dataset()
    grouped = df.groupby(["industry", "month"]).agg(conv=("conversion_probability", "mean")).reset_index()
    return [
        {"x": str(int(r["month"])), "y": str(r["industry"]), "value": round(float(r["conv"]), 2)}
        for _, r in grouped.iterrows()
    ]


def industry_value_heatmap() -> list[dict[str, float | str]]:
    df = load_feature_dataset()
    grouped = df.groupby(["industry", "quarter_of_year"]).agg(value=("expected_sponsorship_value", "mean")).reset_index()
    return [
        {"x": f"Q{int(r['quarter_of_year'])}", "y": str(r["industry"]), "value": round(float(r["value"]), 2)}
        for _, r in grouped.iterrows()
    ]


def executive_metrics() -> dict:
    df = load_feature_dataset()
    month_idx = (
        df.groupby("month")["conversion_probability"].mean().sort_values(ascending=False).index[0]
    )
    top_month = pd.to_datetime(f"2026-{int(month_idx):02d}-01").strftime("%B")
    industry_dist = df["industry"].value_counts().to_dict()
    monthly_success = df.groupby("month")["conversion_probability"].mean().reset_index().to_dict("records")
    funnel = defaultdict(int)
    funnel["Identified"] = len(df)
    funnel["Contacted"] = int(len(df) * 0.65)
    funnel["Negotiation"] = int(len(df) * 0.28)
    funnel["Converted"] = int((df["conversion_probability"] > 65).sum())

    return {
        "total_companies": int(len(df)),
        "avg_partnership_score": round(float(df["partnership_score"].mean()), 2),
        "projected_sponsorship_revenue": round(float(df["expected_sponsorship_value"].sum()), 2),
        "top_outreach_month": top_month,
        "industry_distribution": industry_dist,
        "monthly_outreach_success": monthly_success,
        "sponsorship_funnel": dict(funnel),
    }
