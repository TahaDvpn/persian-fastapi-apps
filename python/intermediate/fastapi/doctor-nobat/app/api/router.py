from fastapi import APIRouter

from app.api.routes.nobat import router as nobat_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(nobat_router)
