from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.route import api_router
from app.core.config import settings
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    yield

    # shutdown
    await engine.dispose()

app = FastAPI(
    title= settings.APP_NAME,
    debug= settings.DEBUG,
    lifespan = lifespan
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {
        "message" : "Welcome to my FastAPI Backend!!",
        "environment": settings.APP_ENV
    }