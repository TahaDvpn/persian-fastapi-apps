from pydantic import BaseModel, Field


class GolCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80)
    rang: str = Field(min_length=1, max_length=40)
    gheymat: int = Field(ge=1)
    mojoodi: int = Field(ge=0)


class GolOut(BaseModel):
    id: int
    nam: str
    rang: str
    gheymat: int
    mojoodi: int
    model_config = {"from_attributes": True}


class SefareshCreate(BaseModel):
    gol_id: int
    nam_kharidar: str = Field(min_length=1, max_length=80)
    tedad: int = Field(ge=1)
    matn_cart: str = Field(default="", max_length=200)


class SefareshOut(BaseModel):
    id: int
    gol_id: int
    nam_kharidar: str
    tedad: int
    mablagh: int
    matn_cart: str
    vaziat: str
    model_config = {"from_attributes": True}
