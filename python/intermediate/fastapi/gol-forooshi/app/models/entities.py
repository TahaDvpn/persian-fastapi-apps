"""مدل گل و سفارش گل‌فروشی."""
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Gol(Base):
    __tablename__ = "gol"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    rang: Mapped[str] = mapped_column(String(40), nullable=False)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)
    mojoodi: Mapped[int] = mapped_column(Integer, nullable=False)

    sefaresh_ha: Mapped[list["SefareshGol"]] = relationship(back_populates="gol")


class SefareshGol(Base):
    __tablename__ = "sefaresh_gol"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    gol_id: Mapped[int] = mapped_column(ForeignKey("gol.id"), index=True)
    nam_kharidar: Mapped[str] = mapped_column(String(80), nullable=False)
    tedad: Mapped[int] = mapped_column(Integer, nullable=False)
    mablagh: Mapped[int] = mapped_column(Integer, nullable=False)
    matn_cart: Mapped[str] = mapped_column(String(200), nullable=False, default="")
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="sabt_shode")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    gol: Mapped[Gol] = relationship(back_populates="sefaresh_ha")
