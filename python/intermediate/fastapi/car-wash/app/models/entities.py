"""مدل بلیت کارواش."""
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class TicketShostesho(Base):
    __tablename__ = "ticket_shostesho"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    pelak: Mapped[str] = mapped_column(String(20), nullable=False, index=True)
    nam_ranande: Mapped[str] = mapped_column(String(80), nullable=False)
    noe_khedmat: Mapped[str] = mapped_column(String(32), nullable=False)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="sabt_shode")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
