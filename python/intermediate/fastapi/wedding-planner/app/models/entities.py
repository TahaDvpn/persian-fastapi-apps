"""مدل عروسی و کارهای چک‌لیست."""
from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Aroosi(Base):
    __tablename__ = "aroosi"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam_aroos: Mapped[str] = mapped_column(String(80), nullable=False)
    nam_damad: Mapped[str] = mapped_column(String(80), nullable=False)
    tarikh: Mapped[date] = mapped_column(Date, nullable=False)
    shahr: Mapped[str] = mapped_column(String(80), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    karha: Mapped[list["KarChecklist"]] = relationship(back_populates="aroosi")


class KarChecklist(Base):
    __tablename__ = "kar_checklist"
    __table_args__ = (UniqueConstraint("aroosi_id", "onvan", name="uq_kar_onvan"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    aroosi_id: Mapped[int] = mapped_column(ForeignKey("aroosi.id"), index=True)
    onvan: Mapped[str] = mapped_column(String(160), nullable=False)
    tartib: Mapped[int] = mapped_column(Integer, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="anjam_nashode")
    tozih: Mapped[str] = mapped_column(String(400), nullable=False, default="")

    aroosi: Mapped[Aroosi] = relationship(back_populates="karha")
