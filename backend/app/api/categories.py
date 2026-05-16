from fastapi import APIRouter
from app.core import tool_registry
from app.schemas import success_response

router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("")
async def list_categories():
    """获取所有分类"""
    categories = tool_registry.get_categories()
    # 构建分类信息（可根据需要扩展）
    category_names = {
        "encoder": "编码转换",
        "formatter": "格式化",
        "text": "文本处理",
        "developer": "开发工具",
        "converter": "转换器",
        "generator": "生成器",
    }
    result = [
        {"id": cat, "name": category_names.get(cat, cat)}
        for cat in categories
    ]
    return success_response(result)