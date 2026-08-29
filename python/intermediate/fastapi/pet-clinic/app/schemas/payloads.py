from datetime import datetime

from pydantic import BaseModel, Field


class HeyvanCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=80)
    noe: str = Field(min_length=1, max_length=40)
    nam_saheb: str = Field(min_length=1, max_length=80)
    sen_sal: int = Field(ge=0, le=40)


class HeyvanOut(BaseModel):
    id: int
    nam: str
    noe: str
    nam_saheb: str
    sen_sal: int
    model_config = {"from_attributes": True}


class ViziteCreate(BaseModel):
    heyvan_id: int
    tarikh_saat: datetime
    elat: str = Field(min_length=1, max_length=200)
    hazine: int = Field(default=0, ge=0)


class ViziteOut(BaseModel):
    id: int
    heyvan_id: int
    tarikh_saat: datetime
    elat: str
    vaziat: str
    hazine: int
    model_config = {"from_attributes": True}
