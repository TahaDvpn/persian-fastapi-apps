from fastapi import APIRouter

from app.api.routes.bime import router as bime_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(bime_router)
