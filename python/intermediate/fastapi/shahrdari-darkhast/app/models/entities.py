from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Darkhast(Base):
    """درخواست شهروند از شهرداری."""

    __tablename__ = "darkhastha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam_shahrvand: Mapped[str] = mapped_column(String(120), nullable=False)
    noe: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    tozih: Mapped[str] = mapped_column(Text, default="")
    vaziat: Mapped[str] = mapped_column(String(16), default="sabt", index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
