from fastapi import APIRouter

from app.api.routes.khabgah import router as khabgah_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(khabgah_router)
