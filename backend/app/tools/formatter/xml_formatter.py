import xml.dom.minidom as minidom
from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class XMLFormatterTool(BaseTool):
    metadata = ToolMetadata(
        id="xml",
        name="XML 格式化",
        description="格式化或压缩 XML 字符串",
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
                    "description": "XML 内容"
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
            dom = minidom.parseString(content)
            if action == "format":
                result = dom.toprettyxml(indent="  ")
            else:
                result = dom.toxml()
        except Exception as e:
            return {"error": f"XML 解析失败: {str(e)}"}

        return {"result": result}
