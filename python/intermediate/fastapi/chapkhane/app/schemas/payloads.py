from pydantic import BaseModel, Field


class KarCreate(BaseModel):
    onvan: str = Field(min_length=1, max_length=160)
    nam_moshtari: str = Field(min_length=1, max_length=80)
    tedad_safhe: int = Field(ge=1, le=5000)
    rang: str = Field(min_length=1, max_length=32)


class KarOut(BaseModel):
    id: int
    onvan: str
    nam_moshtari: str
    tedad_safhe: int
    rang: str
    gheymat: int
    vaziat: str
    model_config = {"from_attributes": True}
