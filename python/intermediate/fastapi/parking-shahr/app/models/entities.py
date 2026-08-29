from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Mantaghe(Base):
    """منطقه پارک شهری با نرخ ساعتی."""

    __tablename__ = "mantagheha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kod: Mapped[str] = mapped_column(String(16), unique=True, index=True)
    nam: Mapped[str] = mapped_column(String(80), nullable=False)
    gheymat_saati: Mapped[int] = mapped_column(Integer, nullable=False)

    bilit_ha: Mapped[list["Bilit"]] = relationship(back_populates="mantaghe")


class Bilit(Base):
    """بلیت پارک برای یک پلاک."""

    __tablename__ = "bilit_ha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    pelak: Mapped[str] = mapped_column(String(16), index=True)
    mantaghe_id: Mapped[int] = mapped_column(ForeignKey("mantagheha.id"), index=True)
    saat_shoro: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    tedad_saat: Mapped[int] = mapped_column(Integer, nullable=False)
    mablagh: Mapped[int] = mapped_column(Integer, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="faal", index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    mantaghe: Mapped[Mantaghe] = relationship(back_populates="bilit_ha")
