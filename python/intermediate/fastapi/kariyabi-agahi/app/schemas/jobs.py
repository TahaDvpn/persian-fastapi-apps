from pydantic import BaseModel, Field


class AgahiCreate(BaseModel):
    onvan: str = Field(min_length=1, max_length=160)
    nam_sherkat: str = Field(min_length=1, max_length=120)
    shahr: str = Field(min_length=1, max_length=80)
    gheymat_hoghugh: float = Field(gt=0)


class AgahiOut(BaseModel):
    id: int
    onvan: str
    nam_sherkat: str
    shahr: str
    gheymat_hoghugh: float
    vaziat: str
    model_config = {"from_attributes": True}


class DarkhastCreate(BaseModel):
    agahi_id: int
    nam_motaghazi: str = Field(min_length=1, max_length=80)
    shomare_tamas: str = Field(min_length=8, max_length=20)
    matn: str = Field(min_length=1)


class DarkhastOut(BaseModel):
    id: int
    agahi_id: int
    nam_motaghazi: str
    shomare_tamas: str
    matn: str
    vaziat: str
    model_config = {"from_attributes": True}
