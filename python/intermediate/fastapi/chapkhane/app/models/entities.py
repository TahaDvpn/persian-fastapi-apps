"""مدل کار چاپ."""
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class KarChap(Base):
    __tablename__ = "kar_chap"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    onvan: Mapped[str] = mapped_column(String(160), nullable=False)
    nam_moshtari: Mapped[str] = mapped_column(String(80), nullable=False)
    tedad_safhe: Mapped[int] = mapped_column(Integer, nullable=False)
    rang: Mapped[str] = mapped_column(String(32), nullable=False)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="sabt")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
