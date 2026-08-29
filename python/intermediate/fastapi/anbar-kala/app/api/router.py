from fastapi import APIRouter

from app.api.routes.anbar import router as anbar_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(anbar_router)
