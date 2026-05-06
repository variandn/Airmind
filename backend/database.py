from motor.motor_asyncio import AsyncIOMotorClient
from .config import get_settings

settings = get_settings()

class Database:
    client: AsyncIOMotorClient = None
    db = None

db_manager = Database()

async def connect_to_mongo():
    db_manager.client = AsyncIOMotorClient(settings.MONGODB_URL)
    db_manager.db = db_manager.client[settings.DATABASE_NAME]
    print("--- Connected to MongoDB Atlas ---")

async def close_mongo_connection():
    db_manager.client.close()
    print("--- MongoDB Connection Closed ---")

def get_database():
    return db_manager.db
