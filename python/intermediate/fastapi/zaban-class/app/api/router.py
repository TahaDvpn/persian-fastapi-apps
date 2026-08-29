from fastapi import APIRouter

from app.api.routes.zaban import router as zaban_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(zaban_router)
