from fastapi import APIRouter
from app.api import tools, execute, categories

router = APIRouter()
router.include_router(tools.router)
router.include_router(execute.router, prefix="/tools")
router.include_router(categories.router)