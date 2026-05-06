from fastapi import APIRouter, HTTPException, Depends
from ..database import get_database
from ..services.prediction import PredictionService
from ..models.prediction import PredictionResponse

router = APIRouter()

@router.get("/pm25", response_model=PredictionResponse)
async def get_pm25_forecast(db = Depends(get_database)):
    """
    Get a 30-minute AI forecast for PM2.5 levels.
    """
    # 1. Fetch last 24 readings for context
    cursor = db.air_quality.find().sort("timestamp", -1).limit(24)
    history = []
    async for doc in cursor:
        history.append(doc)
        
    if not history:
        raise HTTPException(status_code=404, detail="Not enough historical data to generate forecast.")
    
    # 2. Generate forecast
    forecast_data = await PredictionService.get_forecast(history)
    
    return forecast_data
