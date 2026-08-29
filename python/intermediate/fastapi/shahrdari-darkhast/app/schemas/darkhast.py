from pydantic import BaseModel, Field


class DarkhastCreate(BaseModel):
    nam_shahrvand: str = Field(min_length=1, max_length=120, description="نام شهروند")
    noe: str = Field(description="نوع: asfalt, cheragh, fazelab, park")
    tozih: str = Field(default="", max_length=500, description="توضیح")


class DarkhastOut(BaseModel):
    id: int
    nam_shahrvand: str
    noe: str
    tozih: str
    vaziat: str
    model_config = {"from_attributes": True}


class PishraftBody(BaseModel):
    vaziat: str = Field(description="وضعیت بعدی: barresi, anjam, rad")
