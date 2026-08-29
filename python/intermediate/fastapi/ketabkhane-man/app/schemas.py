from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class KetabCreate(BaseModel):
    onvan: str = Field(min_length=1, max_length=200)
    nevisande: str = Field(min_length=1, max_length=120)
    shabak: str = Field(min_length=4, max_length=32)
    tedad_naskh: int = Field(ge=1)


class KetabOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    onvan: str
    nevisande: str
    shabak: str
    tedad_naskh: int
    tedad_azad: int = 0


class OzvCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    shomare_ozviat: str = Field(min_length=1, max_length=32)


class OzvOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str
    shomare_ozviat: str


class AmanatCreate(BaseModel):
    ketab_id: int
    ozv_id: int
    tarikh_amanat: str = Field(min_length=8, max_length=16)


class AmanatOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ketab_id: int
    ozv_id: int
    vaziat: str
    tarikh_amanat: str
    tarikh_bazgasht: str | None
