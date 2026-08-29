"""طرح ورودی/خروجی عروسی — نام فیلدها فینگلیش است."""
from datetime import date

from pydantic import BaseModel, Field


class AroosiCreate(BaseModel):
    nam_aroos: str = Field(min_length=1, max_length=80)
    nam_damad: str = Field(min_length=1, max_length=80)
    tarikh: date
    shahr: str = Field(min_length=1, max_length=80)


class AroosiOut(BaseModel):
    id: int
    nam_aroos: str
    nam_damad: str
    tarikh: date
    shahr: str
    model_config = {"from_attributes": True}


class KarCreate(BaseModel):
    onvan: str = Field(min_length=1, max_length=160)
    tartib: int = Field(ge=1)
    tozih: str = Field(default="", max_length=400)


class KarOut(BaseModel):
    id: int
    aroosi_id: int
    onvan: str
    tartib: int
    vaziat: str
    tozih: str
    model_config = {"from_attributes": True}
