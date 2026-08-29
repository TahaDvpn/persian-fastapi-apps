from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Ozv(Base):
    """عضو باشگاه با شماره یکتا."""

    __tablename__ = "ozvha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nam: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_ozv: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    telephone: Mapped[str] = mapped_column(String(20), nullable=False)

    eshterakha: Mapped[list["Eshterak"]] = relationship(back_populates="ozv")
    hozurha: Mapped[list["Hozur"]] = relationship(back_populates="ozv")


class Eshterak(Base):
    """اشتراک ماهانه یا سالانه."""

    __tablename__ = "eshterakha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    ozv_id: Mapped[int] = mapped_column(ForeignKey("ozvha.id"), index=True)
    noe: Mapped[str] = mapped_column(String(16), nullable=False)  # mahane | salane
    gheymat: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    tarikh_payan: Mapped[date] = mapped_column(Date, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="faal")  # faal | gheire_faal

    ozv: Mapped[Ozv] = relationship(back_populates="eshterakha")


class Hozur(Base):
    """ثبت ورود به باشگاه."""

    __tablename__ = "hozurha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    ozv_id: Mapped[int] = mapped_column(ForeignKey("ozvha.id"), index=True)
    tarikh: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    ozv: Mapped[Ozv] = relationship(back_populates="hozurha")
