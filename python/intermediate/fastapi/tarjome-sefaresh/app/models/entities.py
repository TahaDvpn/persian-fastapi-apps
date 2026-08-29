from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Sefaresh(Base):
    """سفارش ترجمه متن."""

    __tablename__ = "sefareshha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam_moshtari: Mapped[str] = mapped_column(String(120), nullable=False)
    zaban_mabda: Mapped[str] = mapped_column(String(16), nullable=False)
    zaban_maghsad: Mapped[str] = mapped_column(String(16), nullable=False)
    tedad_kalame: Mapped[int] = mapped_column(Integer, nullable=False)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="sabt", index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
