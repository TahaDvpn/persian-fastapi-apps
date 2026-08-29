from pydantic import BaseModel, Field


class OtaghCreate(BaseModel):
    shomare: str = Field(min_length=1, max_length=16, description="شماره اتاق")
    zarfiat: int = Field(ge=1, le=8, description="ظرفیت تخت")
    jensiat: str = Field(description="mard یا zan")


class OtaghOut(BaseModel):
    id: int
    shomare: str
    zarfiat: int
    jensiat: str
    model_config = {"from_attributes": True}


class TakhsisCreate(BaseModel):
    otagh_id: int
    nam_daneshjo: str = Field(min_length=1, max_length=120, description="نام دانشجو")
    jensiat: str = Field(description="mard یا zan")
    shomare_daneshjoi: str = Field(min_length=1, max_length=32, description="شماره دانشجویی")


class TakhsisOut(BaseModel):
    id: int
    otagh_id: int
    nam_daneshjo: str
    jensiat: str
    shomare_daneshjoi: str
    model_config = {"from_attributes": True}
