from datetime import datetime

from pydantic import BaseModel, Field


class PezeshkCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120, description="نام پزشک")
    takhasos: str = Field(min_length=1, max_length=80, description="تخصص")


class PezeshkOut(BaseModel):
    id: int
    nam: str
    takhasos: str
    model_config = {"from_attributes": True}


class NobatCreate(BaseModel):
    pezeshk_id: int
    nam_bimar: str = Field(min_length=1, max_length=120, description="نام بیمار")
    starts_at: datetime
    ends_at: datetime


class NobatOut(BaseModel):
    id: int
    pezeshk_id: int
    nam_bimar: str
    starts_at: datetime
    ends_at: datetime
    vaziat: str
    model_config = {"from_attributes": True}
