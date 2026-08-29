from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Kelas(Base):
    """کلاس زبان با سطح CEFR."""

    __tablename__ = "kelasha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    zaban: Mapped[str] = mapped_column(String(16), nullable=False)
    sath: Mapped[str] = mapped_column(String(8), nullable=False)
    zarfiat: Mapped[int] = mapped_column(Integer, nullable=False)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)

    sabtenamha: Mapped[list["Sabtenam"]] = relationship(back_populates="kelas")


class Sabtenam(Base):
    """ثبت‌نام دانشجو در کلاس زبان."""

    __tablename__ = "sabtenamha"
    __table_args__ = (UniqueConstraint("kelas_id", "nam_daneshjo", name="uq_kelas_daneshjo"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kelas_id: Mapped[int] = mapped_column(ForeignKey("kelasha.id"), index=True)
    nam_daneshjo: Mapped[str] = mapped_column(String(120), nullable=False)
    sath_daneshjo: Mapped[str] = mapped_column(String(8), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    kelas: Mapped[Kelas] = relationship(back_populates="sabtenamha")
