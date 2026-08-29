from pydantic import BaseModel, Field


class SefareshCreate(BaseModel):
    nam_moshtari: str = Field(min_length=1, max_length=120, description="نام مشتری")
    zaban_mabda: str = Field(description="زبان مبدأ مثل fa, en, ar")
    zaban_maghsad: str = Field(description="زبان مقصد")
    tedad_kalame: int = Field(ge=1, le=100000, description="تعداد کلمه")


class SefareshOut(BaseModel):
    id: int
    nam_moshtari: str
    zaban_mabda: str
    zaban_maghsad: str
    tedad_kalame: int
    gheymat: int
    vaziat: str
    model_config = {"from_attributes": True}


class VaziatBody(BaseModel):
    vaziat: str = Field(description="وضعیت بعدی: tarjome یا tahvil")
