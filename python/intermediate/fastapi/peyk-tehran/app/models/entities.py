"""مدل ماموریت پیک تهران."""
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class KarPeyk(Base):
    __tablename__ = "kar_peyk"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    mabda_mahalle: Mapped[str] = mapped_column(String(40), nullable=False)
    maghsad_mahalle: Mapped[str] = mapped_column(String(40), nullable=False)
    nam_ferestande: Mapped[str] = mapped_column(String(80), nullable=False)
    tozih: Mapped[str] = mapped_column(String(200), nullable=False, default="")
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="sabt")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
