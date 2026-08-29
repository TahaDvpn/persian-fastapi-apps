from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class DaruCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    generic_nam: str = ""
    gheymat_rial: int = Field(ge=0)


class DaruOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str
    generic_nam: str
    gheymat_rial: int


class VorudIn(BaseModel):
    shomare_batch: str = Field(min_length=1, max_length=64)
    tedad: int = Field(ge=1)
    tarikh_engheza: str = Field(min_length=8, max_length=16)


class LatOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    daru_id: int
    shomare_batch: str
    tedad: int
    tarikh_engheza: str


class ForushCreate(BaseModel):
    daru_id: int
    tedad: int = Field(ge=1)
    tarikh: str = Field(min_length=8, max_length=16)


class ForushOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    daru_id: int
    tedad: int
    mablagh_rial: int
    tarikh: str
