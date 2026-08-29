from pydantic import BaseModel, Field


class CampaignCreate(BaseModel):
    nam: str = Field(min_length=1, max_length=120, description="نام کمپین")
    hadaf_mablagh: int = Field(ge=1, description="هدف مبلغ به ریال")


class CampaignOut(BaseModel):
    id: int
    nam: str
    hadaf_mablagh: int
    vaziat: str
    model_config = {"from_attributes": True}


class KomakCreate(BaseModel):
    nam_komakkonande: str = Field(min_length=1, max_length=120, description="نام کمک‌کننده")
    mablagh: int = Field(ge=1, description="مبلغ کمک به ریال")


class KomakOut(BaseModel):
    id: int
    campaign_id: int
    nam_komakkonande: str
    mablagh: int
    shomare_peygiri: str
    model_config = {"from_attributes": True}
