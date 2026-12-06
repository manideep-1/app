"""Shared MongoDB connection and get_db dependency for use by server and auth."""
import os
from pathlib import Path
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / ".env")

# Lazy init: do not crash on import if .env is missing; allow server to start and return clear errors.
mongo_url = (os.environ.get("MONGO_URL") or "").strip()
db_name = (os.environ.get("DB_NAME") or "").strip()

if mongo_url and db_name:
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
else:
    client = None
    db = None

DB_NOT_CONFIGURED_MSG = (
    "Database not configured. Copy backend/.env.example to backend/.env, "
    "set MONGO_URL and DB_NAME, and start MongoDB (e.g. run: mongod)."
)


async def get_db():
    if db is None:
        from fastapi import HTTPException
        raise HTTPException(status_code=503, detail=DB_NOT_CONFIGURED_MSG)
    return db
