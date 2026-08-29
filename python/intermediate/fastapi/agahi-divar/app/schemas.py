from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class DasteCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80)


class DasteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nam: str


class AgahiCreate(BaseModel):
    daste_id: int
    onvan: str = Field(min_length=1, max_length=200)
    sharh: str = ""
    gheymat_rial: int = Field(ge=0)
    shahr: str = Field(min_length=1, max_length=80)
    telephone: str = Field(min_length=8, max_length=20)


class AgahiOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    daste_id: int
    onvan: str
    sharh: str
    gheymat_rial: int
    shahr: str
    telephone: str
    vaziat: str
