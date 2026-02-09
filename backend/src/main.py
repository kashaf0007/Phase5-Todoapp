from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from src.config import get_settings
from src.database import create_db_and_tables
from src.api.routes import (
    health,
    tasks,
    auth,
    chat,
    recurring,
    reminders,
    tags,
    task_events,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


settings = get_settings()

app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description=settings.api_description,
    lifespan=lifespan,
)

# 🔥 CORS MUST BE HERE — BEFORE ROUTERS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔥 Preflight handler (critical for browser)
@app.options("/{path:path}")
async def options_handler(path: str):
    return {}

api_router = APIRouter()

api_router.include_router(tasks.router)
api_router.include_router(auth.router, prefix="/auth")
api_router.include_router(recurring.router)
api_router.include_router(reminders.router)
api_router.include_router(tags.router)
api_router.include_router(task_events.router)

app.include_router(api_router, prefix="/api")
app.include_router(chat.router)
app.include_router(health.router)
