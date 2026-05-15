from fastapi import APIRouter

from app.api.routes.pie import router as pie_router

api_router = APIRouter()
api_router.include_router(pie_router, tags=["PIE"])
