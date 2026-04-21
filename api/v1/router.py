from fastapi import APIRouter
from api.v1.endpoints import jobs, resumes

api_router = APIRouter()

# Register all endpoint routes under /api/v1
api_router.include_router(jobs.router, prefix="/jobs", tags=["Jobs"])
api_router.include_router(resumes.router, prefix="/resumes", tags=["Resumes"])
