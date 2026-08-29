from fastapi import APIRouter

from app.api.routes.club import router as club_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(club_router)
