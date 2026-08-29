from pydantic import BaseModel, Field


class BimeCreate(BaseModel):
    shomare_bime: str = Field(min_length=3, max_length=32)
    nam_bimegozar: str = Field(min_length=1, max_length=80)
    saghf_pushesh: float = Field(gt=0)


class BimeOut(BaseModel):
    id: int
    shomare_bime: str
    nam_bimegozar: str
    saghf_pushesh: float
    vaziat: str
    model_config = {"from_attributes": True}


class DarkhastCreate(BaseModel):
    bime_id: int
    mablagh: float = Field(gt=0)
    sharh: str = Field(min_length=1)


class DarkhastOut(BaseModel):
    id: int
    bime_id: int
    mablagh: float
    sharh: str
    vaziat: str
    model_config = {"from_attributes": True}
