from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    brand: str = Field(min_length=1, max_length=40)
    model: str = Field(min_length=1, max_length=80)
    shomare_serie: str = Field(min_length=4, max_length=64)
    nam_moshtari: str = Field(min_length=1, max_length=80)
    moshkel: str = Field(min_length=1, max_length=200)
    zir_garanti: bool = False


class TashkhisBody(BaseModel):
    gheymat: int = Field(ge=0)


class TicketOut(BaseModel):
    id: int
    brand: str
    model: str
    shomare_serie: str
    nam_moshtari: str
    moshkel: str
    zir_garanti: bool
    vaziat: str
    gheymat: int
    model_config = {"from_attributes": True}
