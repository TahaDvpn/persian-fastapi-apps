from pydantic import BaseModel, Field


class SakhtemanCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120)
    address: str = Field(min_length=1, max_length=240)


class SakhtemanOut(BaseModel):
    id: int
    nam: str
    address: str
    model_config = {"from_attributes": True}


class TicketCreate(BaseModel):
    sakhteman_id: int
    onvan: str = Field(min_length=1, max_length=160)
    sharh: str = Field(min_length=1)
    olaviat: str = Field(pattern=r"^(paiin|motavaset|bala)$")


class TicketOut(BaseModel):
    id: int
    sakhteman_id: int
    onvan: str
    sharh: str
    olaviat: str
    vaziat: str
    model_config = {"from_attributes": True}


class VaziatPatch(BaseModel):
    vaziat: str = Field(pattern=r"^(jadid|dar_hal|tamam)$")
