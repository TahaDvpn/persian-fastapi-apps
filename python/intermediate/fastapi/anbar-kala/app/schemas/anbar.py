from datetime import datetime

from pydantic import BaseModel, Field


class KalaCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    shomare_sku: str = Field(min_length=2, max_length=32)
    tedad: int = Field(ge=0)
    hadaghal: int = Field(ge=0)
    gheymat: float = Field(gt=0)


class KalaOut(BaseModel):
    id: int
    nam: str
    shomare_sku: str
    tedad: int
    hadaghal: int
    gheymat: float
    model_config = {"from_attributes": True}


class HarekatCreate(BaseModel):
    kala_id: int
    noe: str = Field(pattern=r"^(vorud|khoruj)$")
    tedad: int = Field(ge=1)


class HarekatOut(BaseModel):
    id: int
    kala_id: int
    noe: str
    tedad: int
    tarikh: datetime | None = None
    model_config = {"from_attributes": True}
