from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Porseshname(Base):
    """پرسشنامهٔ نظرسنجی."""

    __tablename__ = "porseshname"

    id: Mapped[int] = mapped_column(primary_key=True)
    onvan: Mapped[str] = mapped_column(String(200))
    sharh: Mapped[str] = mapped_column(String(500), default="")
    vaziat: Mapped[str] = mapped_column(String(32), default="baz")  # baz / baste
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    soalha: Mapped[list["Soal"]] = relationship(back_populates="porseshname")


class Soal(Base):
    """سؤال پرسشنامه."""

    __tablename__ = "soal"

    id: Mapped[int] = mapped_column(primary_key=True)
    porseshname_id: Mapped[int] = mapped_column(ForeignKey("porseshname.id"), index=True)
    matn: Mapped[str] = mapped_column(String(400))
    noe: Mapped[str] = mapped_column(String(32))  # chandsorati / matni
    gozineha: Mapped[str] = mapped_column(String(500), default="")  # جدا با |

    porseshname: Mapped[Porseshname] = relationship(back_populates="soalha")
    pasokhha: Mapped[list["Pasokh"]] = relationship(back_populates="soal")


class Pasokh(Base):
    """پاسخ یک کاربر به یک سؤال."""

    __tablename__ = "pasokh"

    id: Mapped[int] = mapped_column(primary_key=True)
    soal_id: Mapped[int] = mapped_column(ForeignKey("soal.id"), index=True)
    karbar_nam: Mapped[str] = mapped_column(String(120))
    meghdar: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    soal: Mapped[Soal] = relationship(back_populates="pasokhha")
