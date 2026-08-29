from pydantic import BaseModel, Field


class AgahiCreate(BaseModel):
    onvan: str = Field(min_length=1, max_length=160)
    noe: str = Field(min_length=1, max_length=16)
    metraj: int = Field(ge=1)
    gheymat: int = Field(ge=1)
    mahalle: str = Field(min_length=1, max_length=40)
    tozih: str = Field(default="", max_length=400)


class AgahiOut(BaseModel):
    id: int
    onvan: str
    noe: str
    metraj: int
    gheymat: int
    mahalle: str
    vaziat: str
    tozih: str
    model_config = {"from_attributes": True}
