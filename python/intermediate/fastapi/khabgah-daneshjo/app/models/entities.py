from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Otagh(Base):
    """اتاق خوابگاه با ظرفیت و جنسیت."""

    __tablename__ = "otaghha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    shomare: Mapped[str] = mapped_column(String(16), unique=True, index=True)
    zarfiat: Mapped[int] = mapped_column(Integer, nullable=False)
    jensiat: Mapped[str] = mapped_column(String(8), nullable=False)

    takhsisha: Mapped[list["Takhsis"]] = relationship(back_populates="otagh")


class Takhsis(Base):
    """تخصیص دانشجو به اتاق."""

    __tablename__ = "takhsisha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    otagh_id: Mapped[int] = mapped_column(ForeignKey("otaghha.id"), index=True)
    nam_daneshjo: Mapped[str] = mapped_column(String(120), nullable=False)
    jensiat: Mapped[str] = mapped_column(String(8), nullable=False)
    shomare_daneshjoi: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    otagh: Mapped[Otagh] = relationship(back_populates="takhsisha")
