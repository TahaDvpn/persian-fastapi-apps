from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    model_gooshi: str = Field(min_length=1, max_length=80)
    shomare_serie: str = Field(min_length=4, max_length=64)
    nam_moshtari: str = Field(min_length=1, max_length=80)
    moshkel: str = Field(min_length=1, max_length=200)


class TashkhisBody(BaseModel):
    gheymat_takhmim: int = Field(ge=1)


class TicketOut(BaseModel):
    id: int
    model_gooshi: str
    shomare_serie: str
    nam_moshtari: str
    moshkel: str
    vaziat: str
    gheymat_takhmim: int
    model_config = {"from_attributes": True}
