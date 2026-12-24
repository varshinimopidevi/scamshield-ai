import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from datetime import datetime, timezone

load_dotenv()


class Database:
    def __init__(self):
        self.url = os.getenv("MONGO_URL")

        if not self.url:
            self.url = "mongodb://localhost:27017"

        self.client = AsyncIOMotorClient(
            self.url,
            serverSelectionTimeoutMS=5000
        )

        self.db = self.client.detector_db
        self.logs = self.db.scan_logs

    async def log_result(
        self,
        phone: str,
        message: str,
        verdict: str,
        score: float
    ):
        document = {
            "phone": phone,
            "message": message,
            "verdict": verdict,
            "confidence": score,
            "timestamp": datetime.now(timezone.utc)
        }

        await self.logs.insert_one(document)

    async def get_history(self, limit: int = 20):
        cursor = self.logs.find(
            {},
            {"_id": 0, "phone": 0}
        ).sort("timestamp", -1).limit(limit)

        return await cursor.to_list(length=limit)


db = Database()