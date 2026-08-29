from pydantic import BaseModel, Field


class MahsulCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    gheymat: float = Field(gt=0)
    mojudi: int = Field(ge=0)


class MahsulOut(BaseModel):
    id: int
    nam: str
    gheymat: float
    mojudi: int
    vaziat: str
    model_config = {"from_attributes": True}


class SefarshCreate(BaseModel):
    mahsul_id: int
    tedad: int = Field(ge=1)
    nam_kharidar: str = Field(min_length=1, max_length=80)
    shomare_tamas: str = Field(min_length=8, max_length=20)


class SefarshOut(BaseModel):
    id: int
    mahsul_id: int
    tedad: int
    nam_kharidar: str
    shomare_tamas: str
    gheymat_kol: float
    vaziat: str
    model_config = {"from_attributes": True}
