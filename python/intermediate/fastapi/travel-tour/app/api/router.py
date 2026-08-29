from fastapi import APIRouter

from app.api.routes.tour import router as tour_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(tour_router)
