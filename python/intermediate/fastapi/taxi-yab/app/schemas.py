from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class RanandeCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    pelak: str = Field(min_length=4, max_length=32)


class RanandeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str
    pelak: str
    vaziat: str


class SafarCreate(BaseModel):
    mosafar_nam: str = Field(min_length=1, max_length=120)
    mabda: str = Field(min_length=1, max_length=200)
    maghsad: str = Field(min_length=1, max_length=200)


class SafarOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    mosafar_nam: str
    mabda: str
    maghsad: str
    ranande_id: int | None
    mablagh_rial: int
    vaziat: str


class EkhtesasIn(BaseModel):
    ranande_id: int


class PayanIn(BaseModel):
    mablagh_rial: int = Field(ge=0)
