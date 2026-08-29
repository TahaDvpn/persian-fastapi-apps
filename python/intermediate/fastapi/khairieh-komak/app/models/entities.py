from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Campaign(Base):
    """کمپین نیکوکاری با هدف مبلغ."""

    __tablename__ = "campaigns"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    hadaf_mablagh: Mapped[int] = mapped_column(Integer, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="baz", index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    komakha: Mapped[list["Komak"]] = relationship(back_populates="campaign")


class Komak(Base):
    """یک کمک مالی به کمپین."""

    __tablename__ = "komakha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    campaign_id: Mapped[int] = mapped_column(ForeignKey("campaigns.id"), index=True)
    nam_komakkonande: Mapped[str] = mapped_column(String(120), nullable=False)
    mablagh: Mapped[int] = mapped_column(Integer, nullable=False)
    shomare_peygiri: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    campaign: Mapped[Campaign] = relationship(back_populates="komakha")
