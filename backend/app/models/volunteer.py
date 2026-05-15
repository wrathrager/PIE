from sqlalchemy import Integer, String, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Volunteer(Base):
    __tablename__ = "volunteers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)

    assignments: Mapped[list["VolunteerAssignment"]] = relationship(back_populates="volunteer")


class VolunteerAssignment(Base):
    __tablename__ = "volunteer_assignments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    volunteer_id: Mapped[int] = mapped_column(ForeignKey("volunteers.id"), nullable=False)
    company_name: Mapped[str] = mapped_column(String(180), nullable=False)
    status: Mapped[str] = mapped_column(String(30), default="Not Contacted", nullable=False)
    contact_date: Mapped[Date | None] = mapped_column(Date, nullable=True)
    response_status: Mapped[str] = mapped_column(String(60), default="Pending", nullable=False)

    volunteer: Mapped[Volunteer] = relationship(back_populates="assignments")
