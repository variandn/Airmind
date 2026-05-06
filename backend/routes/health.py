from fastapi import APIRouter, HTTPException, Depends
from ..database import get_database
from ..services.health import calculate_health_score
from ..models.health_score import HealthScoreResponse
from datetime import datetime

router = APIRouter()

@router.get("/", response_model=HealthScoreResponse)
async def get_personal_health_score(db = Depends(get_database)):
    """
    Calculate and return the personal health score based on real-time air quality.
    """
    # 1. Get most recent air quality data
    latest_aq = await db.air_quality.find_one(sort=[("timestamp", -1)])
    
    if not latest_aq:
        raise HTTPException(status_code=404, detail="No air quality data available to calculate score.")
    
    # 2. Calculate score
    result = calculate_health_score(
        pm25=latest_aq["pm25"],
        co2=latest_aq["co2"],
        humidity=latest_aq["humidity"]
    )
    
    # 3. Save to history (Optional: we can just return it for now)
    result["timestamp"] = datetime.utcnow()
    
    return result
