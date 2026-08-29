from pydantic import BaseModel, Field


class KelasCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80, description="نام کلاس")
    saz: str = Field(min_length=1, max_length=40, description="ساز")
    zarfiat: int = Field(ge=1, le=40, description="ظرفیت")
    gheymat: int = Field(ge=1, description="شهریه")


class KelasOut(BaseModel):
    id: int
    nam: str
    saz: str
    zarfiat: int
    gheymat: int
    model_config = {"from_attributes": True}


class SabtenamCreate(BaseModel):
    nam_honarjooz: str = Field(min_length=1, max_length=120, description="نام هنرجو")


class SabtenamOut(BaseModel):
    id: int
    kelas_id: int
    nam_honarjooz: str
    vaziat: str
    model_config = {"from_attributes": True}
