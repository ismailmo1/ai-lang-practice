from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from config import settings
from database import init_db
from src.routes import router

# Initialize database
init_db()

app = FastAPI()

# Parse CORS origins from settings
origins = [origin.strip() for origin in settings.CORS_ORIGINS.split(",")]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include router
app.include_router(router)


class PongResponse(BaseModel):
    message: str


@app.get("/")
def ping() -> PongResponse:
    return PongResponse(message="pong")
