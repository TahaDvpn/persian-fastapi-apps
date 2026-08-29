from datetime import date

from pydantic import BaseModel, Field


class MelkCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    address: str = Field(min_length=1, max_length=240)
    gheymat_mahane: float = Field(gt=0)


class MelkOut(BaseModel):
    id: int
    nam: str
    address: str
    gheymat_mahane: float
    vaziat: str
    model_config = {"from_attributes": True}


class GharardadCreate(BaseModel):
    melk_id: int
    nam_mostajer: str = Field(min_length=1, max_length=80)
    shomare_melli: str = Field(min_length=8, max_length=16)
    tarikh_shoro: date
    tarikh_payan: date


class GharardadOut(BaseModel):
    id: int
    melk_id: int
    nam_mostajer: str
    shomare_melli: str
    tarikh_shoro: date
    tarikh_payan: date
    vaziat: str
    model_config = {"from_attributes": True}
