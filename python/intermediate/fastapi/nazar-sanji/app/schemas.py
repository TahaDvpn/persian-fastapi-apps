from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class PorseshnameCreate(BaseModel):
    onvan: str = Field(min_length=1, max_length=200)
    sharh: str = ""


class PorseshnameOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    onvan: str
    sharh: str
    vaziat: str


class SoalCreate(BaseModel):
    matn: str = Field(min_length=1, max_length=400)
    noe: str = Field(min_length=1, max_length=32)
    gozineha: list[str] = []


class SoalOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    porseshname_id: int
    matn: str
    noe: str
    gozineha: str


class PasokhIn(BaseModel):
    soal_id: int
    meghdar: str = Field(min_length=1)


class PasokhCreate(BaseModel):
    karbar_nam: str = Field(min_length=1, max_length=120)
    javabha: list[PasokhIn]


class PasokhOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    soal_id: int
    karbar_nam: str
    meghdar: str
