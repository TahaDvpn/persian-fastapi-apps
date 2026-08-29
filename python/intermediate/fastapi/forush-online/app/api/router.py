from fastapi import APIRouter

from app.api.routes.shop import router as shop_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(shop_router)
