from fastapi import APIRouter

from app.api.routes.tarjome import router as tarjome_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(tarjome_router)
