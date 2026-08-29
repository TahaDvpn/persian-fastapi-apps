from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class HesabCreate(BaseModel):
    code: str = Field(min_length=1, max_length=32)
    nam: str = Field(min_length=1, max_length=120)
    noe: str = Field(min_length=1, max_length=32)


class HesabOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    code: str
    nam: str
    noe: str
    mande_rial: int = 0


class RadifIn(BaseModel):
    hesab_id: int
    bedehkar_rial: int = Field(ge=0, default=0)
    bestankar_rial: int = Field(ge=0, default=0)
    sharh: str = ""


class SanadCreate(BaseModel):
    shomare: str = Field(min_length=1, max_length=32)
    sharh: str = Field(min_length=1, max_length=300)
    tarikh: str = Field(min_length=8, max_length=16)
    radifha: list[RadifIn]


class RadifOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    hesab_id: int
    bedehkar_rial: int
    bestankar_rial: int
    sharh: str


class SanadOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    shomare: str
    sharh: str
    tarikh: str
    radifha: list[RadifOut] = []
