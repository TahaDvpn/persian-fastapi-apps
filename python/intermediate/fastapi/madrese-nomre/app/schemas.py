from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class DaneshAmuzCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    shomare_danesh_amuzi: str = Field(min_length=1, max_length=32)
    paye: str = Field(min_length=1, max_length=32)


class DaneshAmuzOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str
    shomare_danesh_amuzi: str
    paye: str


class DarsCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80)
    zarib: int = Field(ge=1, le=10)


class DarsOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str
    zarib: int


class NomreCreate(BaseModel):
    danesh_amuz_id: int
    dars_id: int
    nomre: float = Field(ge=0, le=20)
    term: str = Field(min_length=1, max_length=16)


class NomreOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    danesh_amuz_id: int
    dars_id: int
    nomre: float
    term: str
