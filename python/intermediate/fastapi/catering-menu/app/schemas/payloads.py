from datetime import date

from pydantic import BaseModel, Field


class BasteCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80)
    gheymat_nafar: int = Field(ge=1)
    min_nafar: int = Field(ge=1)
    max_nafar: int = Field(ge=1)
    faal: bool = True


class BasteOut(BaseModel):
    id: int
    nam: str
    gheymat_nafar: int
    min_nafar: int
    max_nafar: int
    faal: bool
    model_config = {"from_attributes": True}


class SefareshCreate(BaseModel):
    baste_id: int
    nam_moshtari: str = Field(min_length=1, max_length=80)
    tedad_nafar: int = Field(ge=1)
    tarikh: date


class SefareshOut(BaseModel):
    id: int
    baste_id: int
    nam_moshtari: str
    tedad_nafar: int
    tarikh: date
    vaziat: str
    mablagh_kol: int
    model_config = {"from_attributes": True}
