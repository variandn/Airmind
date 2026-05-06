from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from ..database import get_database
from ..models.air_quality import AirQuality, AirQualityCreate
from datetime import datetime

router = APIRouter()

@router.post("/", response_model=AirQuality, status_code=status.HTTP_201_CREATED)
async def log_air_quality(data: AirQualityCreate, db = Depends(get_database)):
    """
    Log new sensor data to the database.
    """
    new_reading = data.model_dump()
    new_reading["timestamp"] = datetime.utcnow()
    
    result = await db.air_quality.insert_one(new_reading)
    new_reading["_id"] = str(result.inserted_id)
    
    return new_reading

@router.get("/current", response_model=AirQuality)
async def get_current_air_quality(db = Depends(get_database)):
    """
    Get the most recent sensor reading.
    """
    reading = await db.air_quality.find_one(sort=[("timestamp", -1)])
    if not reading:
        raise HTTPException(status_code=404, detail="No data available")
    
    reading["_id"] = str(reading["_id"])
    return reading

@router.get("/history", response_model=List[AirQuality])
async def get_air_quality_history(limit: int = 50, db = Depends(get_database)):
    """
    Get a history of recent sensor readings.
    """
    cursor = db.air_quality.find().sort("timestamp", -1).limit(limit)
    history = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        history.append(doc)
    return history

from ..services.aqi_fetcher import OpenAQService

@router.post("/sync-online", response_model=AirQuality)
async def sync_online_data(city: str = "Kampala", country: str | None = None, db = Depends(get_database)):
    """
    Fetch the latest data from an online dataset (OpenAQ) and sync it to the database.
    """
    online_data = await OpenAQService.fetch_latest_by_city(city, country)
    
    if not online_data:
        raise HTTPException(status_code=404, detail=f"Could not fetch online data for {city}")
    
    # Map online data to our AirQuality model
    new_reading = {
        "pm25": online_data["pm25"],
        "pm10": online_data["pm10"],
        "co2": online_data["co2"],
        "voc": online_data["voc"],
        "temperature": online_data["temperature"],
        "humidity": online_data["humidity"],
        "device_id": f"online_{online_data['source']}_{city}",
        "timestamp": datetime.utcnow()
    }
    
    result = await db.air_quality.insert_one(new_reading)
    new_reading["_id"] = str(result.inserted_id)
    
    return new_reading
