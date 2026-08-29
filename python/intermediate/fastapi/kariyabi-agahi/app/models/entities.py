from sqlalchemy import ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Agahi(Base):
    """آگهی شغلی باز یا بسته."""

    __tablename__ = "agahiha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    onvan: Mapped[str] = mapped_column(String(160), nullable=False)
    nam_sherkat: Mapped[str] = mapped_column(String(120), nullable=False)
    shahr: Mapped[str] = mapped_column(String(80), nullable=False)
    gheymat_hoghugh: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="baz")

    darkhastha: Mapped[list["Darkhast"]] = relationship(back_populates="agahi")


class Darkhast(Base):
    """درخواست همکاری برای یک آگهی."""

    __tablename__ = "darkhastha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    agahi_id: Mapped[int] = mapped_column(ForeignKey("agahiha.id"), index=True)
    nam_motaghazi: Mapped[str] = mapped_column(String(80), nullable=False)
    shomare_tamas: Mapped[str] = mapped_column(String(20), nullable=False)
    matn: Mapped[str] = mapped_column(Text, nullable=False)
    vaziat: Mapped[str] = mapped_column(String(16), default="sabt")

    agahi: Mapped[Agahi] = relationship(back_populates="darkhastha")
