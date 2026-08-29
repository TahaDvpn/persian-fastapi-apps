from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SalonCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    shahr: str = Field(min_length=1, max_length=80)
    tedad_sandal: int = Field(ge=1)


class SalonOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str
    shahr: str
    tedad_sandal: int


class KhadamatCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    modat_daghighe: int = Field(ge=5)
    gheymat_rial: int = Field(ge=0)


class KhadamatOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    salon_id: int
    nam: str
    modat_daghighe: int
    gheymat_rial: int


class NobatCreate(BaseModel):
    salon_id: int
    khadamat_id: int
    moshtari_nam: str = Field(min_length=1, max_length=120)
    saat_shoru: datetime
    saat_payan: datetime


class NobatOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    salon_id: int
    khadamat_id: int
    moshtari_nam: str
    saat_shoru: datetime
    saat_payan: datetime
    vaziat: str
