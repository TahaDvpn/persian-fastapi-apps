from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class GhazaCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    gheymat_rial: int = Field(ge=0)
    mojudi: int = Field(ge=0)


class GhazaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str
    gheymat_rial: int
    mojudi: int


class RadifIn(BaseModel):
    ghaza_id: int
    tedad: int = Field(ge=1)


class SefareshCreate(BaseModel):
    miz_shomare: int = Field(ge=1)
    radifha: list[RadifIn]


class RadifOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ghaza_id: int
    tedad: int
    mablagh_rial: int


class SefareshOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    miz_shomare: int
    vaziat: str
    jam_rial: int
    radifha: list[RadifOut] = []


class VaziatIn(BaseModel):
    vaziat: str
