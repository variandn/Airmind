from pydantic import BaseModel, Field
from datetime import datetime

class HealthScoreBase(BaseModel):
    score: int = Field(..., ge=0, le=100, example=85)
    status: str = Field(..., example="Good")
    recommendation: str = Field(..., example="Perfect conditions for outdoor exercise.")
    pm25_impact: int = Field(..., example=10)
    co2_impact: int = Field(..., example=5)

class HealthScoreCreate(HealthScoreBase):
    user_id: str | None = None

class HealthScoreResponse(HealthScoreBase):
    id: str = Field(None, alias="_id")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
