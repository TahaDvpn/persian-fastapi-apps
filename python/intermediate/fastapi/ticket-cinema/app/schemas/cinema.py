from datetime import datetime

from pydantic import BaseModel, Field


class SansCreate(BaseModel):
    nam_film: str = Field(min_length=1, max_length=160)
    zaman: datetime
    zarfiat: int = Field(ge=1)
    gheymat: float = Field(gt=0)


class SansOut(BaseModel):
    id: int
    nam_film: str
    zaman: datetime
    zarfiat: int
    gheymat: float
    vaziat: str
    model_config = {"from_attributes": True}


class BilitCreate(BaseModel):
    sans_id: int
    nam_moshtari: str = Field(min_length=1, max_length=80)
    shomare_sandali: str = Field(min_length=1, max_length=8)


class BilitOut(BaseModel):
    id: int
    sans_id: int
    nam_moshtari: str
    shomare_sandali: str
    vaziat: str
    model_config = {"from_attributes": True}
