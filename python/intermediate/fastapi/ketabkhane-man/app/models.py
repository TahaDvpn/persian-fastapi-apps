from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Ketab(Base):
    """کتاب موجود در قفسه."""

    __tablename__ = "ketab"

    id: Mapped[int] = mapped_column(primary_key=True)
    onvan: Mapped[str] = mapped_column(String(200))
    nevisande: Mapped[str] = mapped_column(String(120))
    shabak: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    tedad_naskh: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    amanatha: Mapped[list["Amanat"]] = relationship(back_populates="ketab")


class Ozv(Base):
    """عضو کتابخانه."""

    __tablename__ = "ozv"

    id: Mapped[int] = mapped_column(primary_key=True)
    nam: Mapped[str] = mapped_column(String(120))
    shomare_ozviat: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    amanatha: Mapped[list["Amanat"]] = relationship(back_populates="ozv")


class Amanat(Base):
    """امانت یک کتاب به یک عضو."""

    __tablename__ = "amanat"

    id: Mapped[int] = mapped_column(primary_key=True)
    ketab_id: Mapped[int] = mapped_column(ForeignKey("ketab.id"), index=True)
    ozv_id: Mapped[int] = mapped_column(ForeignKey("ozv.id"), index=True)
    vaziat: Mapped[str] = mapped_column(String(32), default="amanat")  # amanat / bargasht
    tarikh_amanat: Mapped[str] = mapped_column(String(16))
    tarikh_bazgasht: Mapped[str | None] = mapped_column(String(16), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    ketab: Mapped[Ketab] = relationship(back_populates="amanatha")
    ozv: Mapped[Ozv] = relationship(back_populates="amanatha")
