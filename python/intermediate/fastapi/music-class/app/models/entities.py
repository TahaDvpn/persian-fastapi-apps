from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Kelas(Base):
    """کلاس آموزش ساز."""

    __tablename__ = "kelasha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    saz: Mapped[str] = mapped_column(String(40), nullable=False)
    zarfiat: Mapped[int] = mapped_column(Integer, nullable=False)
    gheymat: Mapped[int] = mapped_column(Integer, nullable=False)

    sabtenamha: Mapped[list["Sabtenam"]] = relationship(back_populates="kelas")


class Sabtenam(Base):
    """ثبت‌نام یا لیست انتظار هنرجو."""

    __tablename__ = "sabtenamha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kelas_id: Mapped[int] = mapped_column(ForeignKey("kelasha.id"), index=True)
    nam_honarjooz: Mapped[str] = mapped_column(String(120), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    kelas: Mapped[Kelas] = relationship(back_populates="sabtenamha")
