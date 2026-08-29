from fastapi import APIRouter

from app.api.routes.parking import router as parking_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(parking_router)
