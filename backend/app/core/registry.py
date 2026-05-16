from typing import Dict, List, Optional
from app.core.base import BaseTool, ToolMetadata

class ToolRegistry:
    _tools: Dict[str, BaseTool] = {}

    @classmethod
    def register(cls, tool_class: type) -> type:
        """装饰器注册工具类，自动实例化后存储"""
        # 实例化工具类
        instance = tool_class()
        cls._tools[instance.metadata.id] = instance
        return tool_class

    @classmethod
    def get(cls, tool_id: str) -> Optional[BaseTool]:
        return cls._tools.get(tool_id)

    @classmethod
    def list_all(cls) -> List[ToolMetadata]:
        return [tool.metadata for tool in cls._tools.values()]

    @classmethod
    def list_by_category(cls, category: str) -> List[ToolMetadata]:
        return [tool.metadata for tool in cls._tools.values()
                if tool.metadata.category == category]

    @classmethod
    def get_categories(cls) -> List[str]:
        return list(set(tool.metadata.category for tool in cls._tools.values()))

# 全局注册表实例
tool_registry = ToolRegistry()
