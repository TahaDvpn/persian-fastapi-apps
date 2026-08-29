from datetime import datetime

from pydantic import BaseModel, Field


class OstadCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120, description="نام استاد")
    grooh_amoozeshi: str = Field(min_length=1, max_length=80, description="گروه آموزشی")


class OstadOut(BaseModel):
    id: int
    nam: str
    grooh_amoozeshi: str
    model_config = {"from_attributes": True}


class SlotCreate(BaseModel):
    ostad_id: int
    starts_at: datetime
    ends_at: datetime
    zarfiat: int = Field(ge=1, le=20, description="ظرفیت دانشجو")


class SlotOut(BaseModel):
    id: int
    ostad_id: int
    starts_at: datetime
    ends_at: datetime
    zarfiat: int
    model_config = {"from_attributes": True}


class RezervCreate(BaseModel):
    nam_daneshjo: str = Field(min_length=1, max_length=120, description="نام دانشجو")


class RezervOut(BaseModel):
    id: int
    slot_id: int
    nam_daneshjo: str
    model_config = {"from_attributes": True}
