import base64 as b64
from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class Base64Tool(BaseTool):
    metadata = ToolMetadata(
        id="base64",
        name="Base64 编码/解码",
        description="对字符串进行 Base64 编码或解码",
        category="encoder",
        input_schema={
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["encode", "decode"],
                    "description": "操作类型"
                },
                "content": {
                    "type": "string",
                    "description": "输入内容"
                }
            },
            "required": ["action", "content"]
        },
        output_schema={
            "type": "object",
            "properties": {
                "result": {"type": "string", "description": "处理结果"}
            }
        }
    )

    def validate(self, params: Dict[str, Any]) -> Optional[str]:
        if not params.get("content"):
            return "输入内容不能为空"
        return None

    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        action = params.get("action", "encode")
        content = params.get("content", "")

        try:
            if action == "encode":
                result = b64.b64encode(content.encode()).decode()
            else:
                result = b64.b64decode(content.encode()).decode()
        except Exception as e:
            return {"error": f"处理失败: {str(e)}"}

        return {"result": result}
