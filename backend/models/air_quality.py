from pydantic import BaseModel, Field
from datetime import datetime

class AirQualityBase(BaseModel):
    pm25: float = Field(..., example=12.5)
    pm10: float = Field(..., example=35.0)
    co2: float = Field(..., example=650.0)
    voc: float = Field(..., example=120.0)
    temperature: float = Field(..., example=22.5)
    humidity: float = Field(..., example=45.0)
    device_id: str = Field(..., example="sensor_01")

class AirQualityCreate(AirQualityBase):
    pass

class AirQuality(AirQualityBase):
    id: str = Field(None, alias="_id")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "pm25": 12.5,
                "pm10": 35.0,
                "co2": 650.0,
                "voc": 120.0,
                "temperature": 22.5,
                "humidity": 45.0,
                "device_id": "sensor_01",
                "timestamp": "2024-05-06T00:00:00"
            }
        }
