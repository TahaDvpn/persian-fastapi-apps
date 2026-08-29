from pydantic import BaseModel, Field


class KelasCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80, description="نام کلاس")
    zaban: str = Field(description="زبان: en, de, fr, ar, fa")
    sath: str = Field(description="سطح: A1 A2 B1 B2 C1")
    zarfiat: int = Field(ge=1, le=40, description="ظرفیت")
    gheymat: int = Field(ge=1, description="شهریه")


class KelasOut(BaseModel):
    id: int
    nam: str
    zaban: str
    sath: str
    zarfiat: int
    gheymat: int
    model_config = {"from_attributes": True}


class SabtenamCreate(BaseModel):
    nam_daneshjo: str = Field(min_length=1, max_length=120, description="نام دانشجو")
    sath_daneshjo: str = Field(description="سطح دانشجو")


class SabtenamOut(BaseModel):
    id: int
    kelas_id: int
    nam_daneshjo: str
    sath_daneshjo: str
    model_config = {"from_attributes": True}
