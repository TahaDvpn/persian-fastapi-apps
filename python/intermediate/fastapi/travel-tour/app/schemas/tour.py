from pydantic import BaseModel, Field


class TourCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    maghsad: str = Field(min_length=1, max_length=80)
    zarfiat: int = Field(ge=1)
    gheymat: float = Field(gt=0)


class TourOut(BaseModel):
    id: int
    nam: str
    maghsad: str
    zarfiat: int
    gheymat: float
    vaziat: str
    model_config = {"from_attributes": True}


class SabtenamCreate(BaseModel):
    tour_id: int
    nam_mosafer: str = Field(min_length=1, max_length=80)
    shomare_melli: str = Field(min_length=8, max_length=16)
    tedad_nafar: int = Field(ge=1)


class SabtenamOut(BaseModel):
    id: int
    tour_id: int
    nam_mosafer: str
    shomare_melli: str
    tedad_nafar: int
    vaziat: str
    model_config = {"from_attributes": True}
