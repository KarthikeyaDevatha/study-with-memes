from fastapi import FastAPI
from app.api.routes import router
from app.db.database import engine, Base
import asyncio

app = FastAPI(title="StudyMemes API")
app.include_router(router)

@app.on_event("startup")
async def startup():
    # create sql tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
