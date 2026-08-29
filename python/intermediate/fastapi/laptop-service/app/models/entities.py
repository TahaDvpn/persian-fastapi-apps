"""مدل تیکت تعمیر لپ‌تاپ."""
from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class TicketLap(Base):
    __tablename__ = "ticket_lap"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    brand: Mapped[str] = mapped_column(String(40), nullable=False)
    model: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_serie: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    nam_moshtari: Mapped[str] = mapped_column(String(80), nullable=False)
    moshkel: Mapped[str] = mapped_column(String(200), nullable=False)
    zir_garanti: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="paziresh")
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
