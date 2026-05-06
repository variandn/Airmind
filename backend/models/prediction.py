from pydantic import BaseModel, Field
from datetime import datetime
from typing import List

class PredictionItem(BaseModel):
    timestamp: datetime
    value: float
    label: str # e.g., "5m", "10m", etc.

class PredictionResponse(BaseModel):
    metric: str = Field(..., example="pm25")
    current_value: float
    forecast: List[PredictionItem]
    model_type: str = "LSTM"
    confidence_score: float = 0.95
