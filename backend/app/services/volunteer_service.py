from sqlalchemy import case, func
from sqlalchemy.orm import Session

from app.models.volunteer import Volunteer, VolunteerAssignment
from app.schemas.pie import AssignmentCreate, VolunteerCreate, VolunteerDashboard, VolunteerStats


VALID_STATUSES = {"Not Contacted", "Contacted", "In Progress", "Negotiation", "Converted"}


def create_volunteer(db: Session, payload: VolunteerCreate) -> Volunteer:
    volunteer = Volunteer(name=payload.name)
    db.add(volunteer)
    db.commit()
    db.refresh(volunteer)
    return volunteer


def assign_company(db: Session, payload: AssignmentCreate) -> VolunteerAssignment:
    status = payload.status if payload.status in VALID_STATUSES else "Not Contacted"
    assignment = VolunteerAssignment(
        volunteer_id=payload.volunteer_id,
        company_name=payload.company_name,
        status=status,
        contact_date=payload.contact_date,
        response_status=payload.response_status,
    )
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    return assignment


def dashboard_stats(db: Session) -> VolunteerDashboard:
    rows = (
        db.query(
            Volunteer.name,
            func.count(VolunteerAssignment.id),
            func.sum(case((VolunteerAssignment.status == "Converted", 1), else_=0)),
        )
        .join(VolunteerAssignment, Volunteer.id == VolunteerAssignment.volunteer_id, isouter=True)
        .group_by(Volunteer.id)
        .all()
    )

    stats: list[VolunteerStats] = []
    for name, total, converted in rows:
        total = int(total or 0)
        converted = int(converted or 0)
        rate = (converted / total * 100) if total else 0.0
        stats.append(
            VolunteerStats(
                volunteer_name=name,
                total_assigned=total,
                converted=converted,
                conversion_rate=round(rate, 2),
            )
        )

    pending = (
        db.query(func.count(VolunteerAssignment.id))
        .filter(VolunteerAssignment.status.in_(["Not Contacted", "Contacted", "In Progress"]))
        .scalar()
    )
    top = sorted(stats, key=lambda x: x.conversion_rate, reverse=True)[:3]
    return VolunteerDashboard(pending_outreach=int(pending or 0), top_performers=top, all_stats=stats)


def list_volunteers(db: Session) -> list[Volunteer]:
    return db.query(Volunteer).order_by(Volunteer.name.asc()).all()
