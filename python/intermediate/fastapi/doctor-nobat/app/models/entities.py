from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Pezeshk(Base):
    """پزشک با تخصص."""

    __tablename__ = "pezeshkha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), nullable=False)
    takhasos: Mapped[str] = mapped_column(String(80), nullable=False, index=True)

    nobatha: Mapped[list["Nobat"]] = relationship(back_populates="pezeshk")


class Nobat(Base):
    """نوبت ویزیت بیمار."""

    __tablename__ = "nobatha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    pezeshk_id: Mapped[int] = mapped_column(ForeignKey("pezeshkha.id"), index=True)
    nam_bimar: Mapped[str] = mapped_column(String(120), nullable=False)
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    ends_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="sabt", index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    pezeshk: Mapped[Pezeshk] = relationship(back_populates="nobatha")
