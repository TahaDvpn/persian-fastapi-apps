from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    pelak: str = Field(min_length=4, max_length=20)
    nam_ranande: str = Field(min_length=1, max_length=80)
    noe_khedmat: str = Field(min_length=1, max_length=32)


class TicketOut(BaseModel):
    id: int
    pelak: str
    nam_ranande: str
    noe_khedmat: str
    gheymat: int
    vaziat: str
    model_config = {"from_attributes": True}
