from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from app.core.exceptions import ToolError
from app.api import router as api_router
from app.database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时初始化数据库
    await init_db()
    # 导入并注册所有工具
    from app.tools import base64, json_formatter, xml_formatter, sql_formatter, html_formatter, url_encode, hash, prompt_compress, diff
    yield

app = FastAPI(
    title="ToolHub API",
    version="1.0.0",
    lifespan=lifespan
)

# 异常处理
@app.exception_handler(ToolError)
async def tool_error_handler(request: Request, exc: ToolError):
    status_map = {
        "TOOL_NOT_FOUND": 404,
        "INVALID_PARAMS": 400,
        "EXECUTION_ERROR": 500,
    }
    return JSONResponse(
        status_code=status_map.get(exc.code, 500),
        content={
            "success": False,
            "data": None,
            "error": {"code": exc.code, "message": exc.message}
        }
    )

# API 路由
app.include_router(api_router, prefix="/api/v1")

# 健康检查
@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "toolhub-backend"}