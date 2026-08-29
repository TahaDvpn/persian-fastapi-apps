from fastapi import APIRouter

from app.api.routes.hamayesh import router as hamayesh_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(hamayesh_router)
