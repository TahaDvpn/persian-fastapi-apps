from datetime import date

from pydantic import BaseModel, Field


class BasteCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80, description="نام بسته")
    gheymat: int = Field(ge=1, description="قیمت بسته")
    tedad_rooz: int = Field(ge=1, le=60, description="مهلت به روز")


class BasteOut(BaseModel):
    id: int
    nam: str
    gheymat: int
    tedad_rooz: int
    model_config = {"from_attributes": True}


class SefareshCreate(BaseModel):
    baste_id: int
    nam_moshtari: str = Field(min_length=1, max_length=120, description="نام مشتری")
    tozih: str = Field(default="", max_length=500, description="شرح کار")
    shoro: date | None = Field(default=None, description="تاریخ شروع برای محاسبه موعد")


class SefareshOut(BaseModel):
    id: int
    baste_id: int
    nam_moshtari: str
    tozih: str
    moadl: date
    vaziat: str
    gheymat: int
    model_config = {"from_attributes": True}


class VaziatBody(BaseModel):
    vaziat: str = Field(description="وضعیت بعدی: dar_tarahi یا tahvil")
