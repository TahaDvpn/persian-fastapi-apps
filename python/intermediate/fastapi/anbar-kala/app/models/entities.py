from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Kala(Base):
    """کالای انبار با حداقل موجودی."""

    __tablename__ = "kalaha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(120), nullable=False)
    shomare_sku: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    tedad: Mapped[int] = mapped_column(Integer, default=0)
    hadaghal: Mapped[int] = mapped_column(Integer, nullable=False)
    gheymat: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)

    harekatha: Mapped[list["Harekat"]] = relationship(back_populates="kala")


class Harekat(Base):
    """حرکت ورود یا خروج."""

    __tablename__ = "harekatha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kala_id: Mapped[int] = mapped_column(ForeignKey("kalaha.id"), index=True)
    noe: Mapped[str] = mapped_column(String(16), nullable=False)  # vorud | khoruj
    tedad: Mapped[int] = mapped_column(Integer, nullable=False)
    tarikh: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    kala: Mapped[Kala] = relationship(back_populates="harekatha")
