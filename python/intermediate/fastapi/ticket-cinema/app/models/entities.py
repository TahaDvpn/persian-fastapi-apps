from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Sans(Base):
    """سانس نمایش فیلم."""

    __tablename__ = "sansha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam_film: Mapped[str] = mapped_column(String(160), nullable=False)
    zaman: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    zarfiat: Mapped[int] = mapped_column(Integer, nullable=False)
    gheymat: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="baz")

    bilitha: Mapped[list["Bilit"]] = relationship(back_populates="sans")


class Bilit(Base):
    """بلیت با شماره صندلی یکتا در هر سانس."""

    __tablename__ = "bilitha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    sans_id: Mapped[int] = mapped_column(ForeignKey("sansha.id"), index=True)
    nam_moshtari: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_sandali: Mapped[str] = mapped_column(String(8), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="rezerv")  # rezerv | laghv

    sans: Mapped[Sans] = relationship(back_populates="bilitha")
