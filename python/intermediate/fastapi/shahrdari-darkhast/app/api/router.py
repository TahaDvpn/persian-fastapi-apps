from fastapi import APIRouter

from app.api.routes.darkhast import router as darkhast_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(darkhast_router)
