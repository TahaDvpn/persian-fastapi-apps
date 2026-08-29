from datetime import datetime

from pydantic import BaseModel, Field


class MantagheCreate(BaseModel):
    kod: str = Field(min_length=1, max_length=16, description="کد منطقه")
    nam: str = Field(min_length=1, max_length=80, description="نام منطقه")
    gheymat_saati: int = Field(ge=1, description="قیمت هر ساعت")


class MantagheOut(BaseModel):
    id: int
    kod: str
    nam: str
    gheymat_saati: int
    model_config = {"from_attributes": True}


class BilitCreate(BaseModel):
    pelak: str = Field(min_length=1, max_length=16, description="پلاک خودرو")
    mantaghe_id: int
    saat_shoro: datetime
    tedad_saat: int = Field(ge=1, le=24, description="تعداد ساعت")


class BilitOut(BaseModel):
    id: int
    pelak: str
    mantaghe_id: int
    saat_shoro: datetime
    tedad_saat: int
    mablagh: int
    vaziat: str
    model_config = {"from_attributes": True}
