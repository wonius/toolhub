from fastapi import APIRouter
from fastapi.responses import JSONResponse
from app.core import ToolExecutor
from app.core.exceptions import ToolNotFoundError, InvalidParamsError, ExecutionError
from app.schemas import ExecuteRequest, success_response

router = APIRouter(tags=["execute"])

@router.post("/{tool_id}/execute")
async def execute_tool(tool_id: str, request: ExecuteRequest):
    """执行工具"""
    try:
        # 合并 params 和 options
        params = {**request.params, **(request.options or {})}
        result = ToolExecutor.execute(tool_id, params)
        return success_response(result)
    except ToolNotFoundError as e:
        return JSONResponse(
            status_code=404,
            content={"success": False, "error": {"code": e.code, "message": e.message}}
        )
    except InvalidParamsError as e:
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": {"code": e.code, "message": e.message}}
        )
    except ExecutionError as e:
        return JSONResponse(
            status_code=500,
            content={"success": False, "error": {"code": e.code, "message": e.message}}
        )