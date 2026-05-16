from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class SQLFormatterTool(BaseTool):
    metadata = ToolMetadata(
        id="sql",
        name="SQL 格式化",
        description="格式化 SQL 查询语句",
        category="formatter",
        input_schema={
            "type": "object",
            "properties": {
                "content": {
                    "type": "string",
                    "description": "SQL 内容"
                }
            },
            "required": ["content"]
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
        content = params.get("content", "")

        keywords = ['SELECT', 'FROM', 'WHERE', 'AND', 'OR', 'JOIN', 'LEFT', 'RIGHT', 'INNER', 'OUTER', 'ON', 'ORDER BY', 'GROUP BY', 'HAVING', 'LIMIT', 'OFFSET', 'INSERT', 'UPDATE', 'DELETE', 'SET', 'VALUES', 'CREATE', 'TABLE', 'INDEX', 'DROP']

        result = content
        for kw in keywords:
            result = result.replace(kw.lower(), kw)

        lines = result.split('\n')
        formatted_lines = []
        indent_level = 0
        for line in lines:
            stripped = line.strip()
            if not stripped:
                continue
            if stripped.startswith(')'):
                indent_level = max(0, indent_level - 1)
            formatted_lines.append('  ' * indent_level + stripped)
            if stripped.endswith('('):
                indent_level += 1

        return {"result": '\n'.join(formatted_lines)}
