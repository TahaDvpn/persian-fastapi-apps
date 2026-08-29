from sqlalchemy import ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Tour(Base):
    """تور با مقصد و ظرفیت محدود."""

    __tablename__ = "tourha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), nullable=False)
    maghsad: Mapped[str] = mapped_column(String(80), nullable=False)
    zarfiat: Mapped[int] = mapped_column(Integer, nullable=False)
    gheymat: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="baz")  # baz | baste

    sabtenamha: Mapped[list["Sabtenam"]] = relationship(back_populates="tour")


class Sabtenam(Base):
    """ثبت‌نام مسافر روی یک تور."""

    __tablename__ = "sabtenamha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tour_id: Mapped[int] = mapped_column(ForeignKey("tourha.id"), index=True)
    nam_mosafer: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_melli: Mapped[str] = mapped_column(String(16), nullable=False)
    tedad_nafar: Mapped[int] = mapped_column(Integer, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="taeed")  # taeed | entezar

    tour: Mapped[Tour] = relationship(back_populates="sabtenamha")
