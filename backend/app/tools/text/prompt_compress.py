from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry


@tool_registry.register
class PromptCompressTool(BaseTool):
    metadata = ToolMetadata(
        id="prompt-compress",
        name="Prompt 压缩/解压缩",
        description="压缩：将换行符和英文双引号转换为转义格式；解压缩：还原",
        category="text",
        input_schema={
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["compress", "decompress"],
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
        action = params.get("action", "compress")
        content = params.get("content", "")

        if action == "compress":
            result = self._compress(content)
        else:
            result = self._decompress(content)

        return {"result": result}

    def _compress(self, text: str) -> str:
        # 换行符 -> \n 字符串（两个字符）
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        text = text.replace('\n', '\\n')

        # 英文双引号 -> 中文双引号（成对替换）
        result = []
        i = 0
        quote_open = False
        while i < len(text):
            if text[i] == '"':
                if not quote_open:
                    result.append('“')  # 中文左引号 "
                    quote_open = True
                else:
                    result.append('”')  # 中文右引号 "
                    quote_open = False
                i += 1
            else:
                result.append(text[i])
                i += 1
        return ''.join(result)

    def _decompress(self, text: str) -> str:
        # \n 字符串 -> 换行符
        text = text.replace('\\n', '\n')
        # 中文双引号 -> 英文双引号
        text = text.replace('“', '"').replace('”', '"')
        return text