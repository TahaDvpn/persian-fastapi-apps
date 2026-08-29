"""مدل حیوان خانگی و ویزیت."""
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class HeyvanKhanegi(Base):
    __tablename__ = "heyvan_khanegi"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), nullable=False)
    noe: Mapped[str] = mapped_column(String(40), nullable=False)
    nam_saheb: Mapped[str] = mapped_column(String(80), nullable=False)
    sen_sal: Mapped[int] = mapped_column(Integer, nullable=False)

    vizite_ha: Mapped[list["Vizite"]] = relationship(back_populates="heyvan")


class Vizite(Base):
    __tablename__ = "vizite"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    heyvan_id: Mapped[int] = mapped_column(ForeignKey("heyvan_khanegi.id"), index=True)
    tarikh_saat: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    elat: Mapped[str] = mapped_column(String(200), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="dar_entezar")
    hazine: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    heyvan: Mapped[HeyvanKhanegi] = relationship(back_populates="vizite_ha")
