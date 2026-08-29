from fastapi import APIRouter

from app.api.routes.endpoints import router as domain_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(domain_router)
