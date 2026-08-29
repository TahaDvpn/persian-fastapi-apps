from fastapi import APIRouter

from app.api.routes.ejare import router as ejare_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(ejare_router)
