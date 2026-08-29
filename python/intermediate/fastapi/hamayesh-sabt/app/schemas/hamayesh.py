from datetime import date

from pydantic import BaseModel, Field


class HamayeshCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=160)
    tarikh: date
    zarfiat: int = Field(ge=1)
    gheymat: float = Field(gt=0)


class HamayeshOut(BaseModel):
    id: int
    nam: str
    tarikh: date
    zarfiat: int
    gheymat: float
    vaziat: str
    model_config = {"from_attributes": True}


class SabtCreate(BaseModel):
    hamayesh_id: int
    nam_sherkatkonande: str = Field(min_length=1, max_length=80)
    shomare_melli: str = Field(min_length=8, max_length=16)
    noe_bilit: str = Field(pattern=r"^(adi|vip)$")


class SabtOut(BaseModel):
    id: int
    hamayesh_id: int
    nam_sherkatkonande: str
    shomare_melli: str
    noe_bilit: str
    gheymat: float
    vaziat: str
    model_config = {"from_attributes": True}
