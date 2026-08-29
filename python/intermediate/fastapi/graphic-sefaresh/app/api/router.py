from fastapi import APIRouter

from app.api.routes.graphic import router as graphic_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(graphic_router)
