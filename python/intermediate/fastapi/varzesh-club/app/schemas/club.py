from datetime import date, datetime

from pydantic import BaseModel, Field


class OzvCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80)
    shomare_ozv: str = Field(min_length=3, max_length=32)
    telephone: str = Field(min_length=8, max_length=20)


class OzvOut(BaseModel):
    id: int
    nam: str
    shomare_ozv: str
    telephone: str
    model_config = {"from_attributes": True}


class EshterakCreate(BaseModel):
    ozv_id: int
    noe: str = Field(pattern=r"^(mahane|salane)$")
    gheymat: float = Field(gt=0)
    tarikh_payan: date


class EshterakOut(BaseModel):
    id: int
    ozv_id: int
    noe: str
    gheymat: float
    tarikh_payan: date
    vaziat: str
    model_config = {"from_attributes": True}


class HozurCreate(BaseModel):
    ozv_id: int


class HozurOut(BaseModel):
    id: int
    ozv_id: int
    tarikh: datetime | None = None
    model_config = {"from_attributes": True}
