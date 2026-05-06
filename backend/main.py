from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from .database import connect_to_mongo, close_mongo_connection, get_database
from .routes import auth, air_quality, health, alerts, predictions, chatbot

import asyncio
from .services.aqi_fetcher import OpenAQService
from .routes.air_quality import sync_online_data

async def auto_sync_task(db):
    """Background task to sync data every 5 minutes."""
    while True:
        try:
            print("--- Auto-Sync: Fetching latest data ---")
            # We use the existing sync logic
            await sync_online_data(city="Kampala", db=db)
        except Exception as e:
            print(f"Auto-sync failed: {e}")
        await asyncio.sleep(300) # 5 minutes

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Connect to DB
    await connect_to_mongo()
    db = get_database()
    
    # Start background task
    asyncio.create_task(auto_sync_task(db))
    
    yield
    # Shutdown: Close connection
    await close_mongo_connection()

app = FastAPI(
    title="Air-Health AI API",
    description="Professional Air Quality and Health Monitoring System",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root Endpoint
@app.get("/")
async def root():
    return {
        "message": "Welcome to Air-Health AI API",
        "status": "online",
        "docs": "/docs"
    }

# Include Routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(air_quality.router, prefix="/air-quality", tags=["Air Quality"])
app.include_router(health.router, prefix="/health", tags=["Health Metrics"])
# app.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])
app.include_router(predictions.router, prefix="/predictions", tags=["Predictions"])
app.include_router(chatbot.router, prefix="/chatbot", tags=["Chatbot"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
