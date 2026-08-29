"""مدل آگهی املاک."""
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class AgahiAmlak(Base):
    __tablename__ = "agahi_amlak"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    onvan: Mapped[str] = mapped_column(String(160), nullable=False)
    noe: Mapped[str] = mapped_column(String(16), nullable=False)
    metraj: Mapped[int] = mapped_column(Integer, nullable=False)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)
    mahalle: Mapped[str] = mapped_column(String(40), nullable=False, index=True)
    vaziat: Mapped[str] = mapped_column(String(32), nullable=False, default="faal")
    tozih: Mapped[str] = mapped_column(String(400), nullable=False, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
