from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class MoshaverCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    reshte: str = Field(min_length=1, max_length=80)
    mablagh_jalase_rial: int = Field(ge=0)


class MoshaverOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str
    reshte: str
    mablagh_jalase_rial: int


class NobatCreate(BaseModel):
    moshaver_id: int
    moshtari_nam: str = Field(min_length=1, max_length=120)
    saat_shoru: datetime
    saat_payan: datetime


class NobatOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    moshaver_id: int
    moshtari_nam: str
    saat_shoru: datetime
    saat_payan: datetime
    vaziat: str
