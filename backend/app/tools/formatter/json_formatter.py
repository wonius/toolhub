import json
from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class JSONFormatterTool(BaseTool):
    metadata = ToolMetadata(
        id="json",
        name="JSON 格式化",
        description="格式化或压缩 JSON 字符串",
        category="formatter",
        input_schema={
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["format", "minify"],
                    "description": "操作类型"
                },
                "content": {
                    "type": "string",
                    "description": "JSON 内容"
                },
                "indent": {
                    "type": "integer",
                    "description": "缩进空格",
                    "default": 2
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
        action = params.get("action", "format")
        content = params.get("content", "")
        indent = params.get("indent", 2)

        try:
            parsed = json.loads(content)
            if action == "format":
                result = json.dumps(parsed, indent=indent, ensure_ascii=False)
            else:
                result = json.dumps(parsed, separators=(',', ':'))
        except json.JSONDecodeError as e:
            return {"error": f"JSON 解析失败: {str(e)}"}
        except Exception as e:
            return {"error": f"处理失败: {str(e)}"}

        return {
            "result": result,
            "parsed": parsed
        }