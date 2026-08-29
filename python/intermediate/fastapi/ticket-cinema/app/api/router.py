from fastapi import APIRouter

from app.api.routes.cinema import router as cinema_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(cinema_router)
