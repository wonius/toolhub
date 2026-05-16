import re
from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class HTMLFormatterTool(BaseTool):
    metadata = ToolMetadata(
        id="html",
        name="HTML 格式化",
        description="格式化或压缩 HTML 代码",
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
                    "description": "HTML 内容"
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

        try:
            if action == "format":
                result = re.sub(r'>([^\n])', r'>\n\1', content)
                result = re.sub(r'>\s+<', '>\n<', result)
            else:
                result = re.sub(r'\s+', ' ', content)
                result = re.sub(r'<!--.*?-->', '', result)
                result = re.sub(r'>\s+<', '><', result)

            result = result.strip()
        except Exception as e:
            return {"error": f"处理失败: {str(e)}"}

        return {"result": result}
