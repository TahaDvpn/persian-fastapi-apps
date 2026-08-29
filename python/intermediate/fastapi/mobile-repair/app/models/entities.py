"""مدل تیکت تعمیر گوشی."""
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class TicketTamirGooshi(Base):
    __tablename__ = "ticket_tamir_gooshi"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    model_gooshi: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_serie: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    nam_moshtari: Mapped[str] = mapped_column(String(80), nullable=False)
    moshkel: Mapped[str] = mapped_column(String(200), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="darkhast")
    gheymat_takhmim: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
