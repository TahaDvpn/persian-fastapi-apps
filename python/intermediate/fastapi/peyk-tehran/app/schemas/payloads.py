from pydantic import BaseModel, Field


class KarCreate(BaseModel):
    mabda_mahalle: str = Field(min_length=1, max_length=40)
    maghsad_mahalle: str = Field(min_length=1, max_length=40)
    nam_ferestande: str = Field(min_length=1, max_length=80)
    tozih: str = Field(default="", max_length=200)


class KarOut(BaseModel):
    id: int
    mabda_mahalle: str
    maghsad_mahalle: str
    nam_ferestande: str
    tozih: str
    gheymat: int
    vaziat: str
    model_config = {"from_attributes": True}
