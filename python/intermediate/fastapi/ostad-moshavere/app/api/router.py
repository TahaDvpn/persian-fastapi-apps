from fastapi import APIRouter

from app.api.routes.moshavere import router as moshavere_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(moshavere_router)
