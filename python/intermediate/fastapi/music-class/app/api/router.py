from fastapi import APIRouter

from app.api.routes.music import router as music_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(music_router)
