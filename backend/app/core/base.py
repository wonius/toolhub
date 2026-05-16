from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from dataclasses import dataclass, field

@dataclass
class ToolMetadata:
    id: str
    name: str
    description: str
    category: str
    input_schema: Dict[str, Any] = field(default_factory=dict)
    output_schema: Dict[str, Any] = field(default_factory=dict)
    sync_execution: bool = True

class BaseTool(ABC):
    metadata: ToolMetadata

    @abstractmethod
    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """执行工具逻辑，返回结果字典"""
        pass

    def validate(self, params: Dict[str, Any]) -> Optional[str]:
        """验证输入参数，返回错误信息或 None"""
        return None
