from fastapi import APIRouter
from app.core import tool_registry
from app.schemas import success_response

router = APIRouter(prefix="/tools", tags=["tools"])

@router.get("")
async def list_tools():
    """获取所有工具列表"""
    tools = tool_registry.list_all()
    return success_response(tools)

@router.get("/{tool_id}")
async def get_tool(tool_id: str):
    """获取工具详情"""
    tool = tool_registry.get(tool_id)
    if not tool:
        from app.schemas import error_response
        return error_response("TOOL_NOT_FOUND", f"工具不存在: {tool_id}")
    return success_response(tool.metadata)

@router.get("/{tool_id}/schema")
async def get_tool_schema(tool_id: str):
    """获取工具 schema"""
    tool = tool_registry.get(tool_id)
    if not tool:
        from app.schemas import error_response
        return error_response("TOOL_NOT_FOUND", f"工具不存在: {tool_id}")
    return success_response({
        "input_schema": tool.metadata.input_schema,
        "output_schema": tool.metadata.output_schema
    })