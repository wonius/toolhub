import hashlib
from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class HashTool(BaseTool):
    metadata = ToolMetadata(
        id="hash",
        name="哈希计算",
        description="计算字符串的 MD5、SHA1、SHA256、SHA512 哈希值",
        category="encoder",
        input_schema={
            "type": "object",
            "properties": {
                "algorithm": {
                    "type": "string",
                    "enum": ["md5", "sha1", "sha256", "sha512"],
                    "description": "哈希算法"
                },
                "content": {
                    "type": "string",
                    "description": "输入内容"
                }
            },
            "required": ["algorithm", "content"]
        },
        output_schema={
            "type": "object",
            "properties": {
                "result": {"type": "string", "description": "哈希结果"}
            }
        }
    )

    def validate(self, params: Dict[str, Any]) -> Optional[str]:
        if not params.get("content"):
            return "输入内容不能为空"
        return None

    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        algorithm = params.get("algorithm", "sha256")
        content = params.get("content", "")

        try:
            hash_obj = hashlib.new(algorithm)
            hash_obj.update(content.encode())
            result = hash_obj.hexdigest()
        except Exception as e:
            return {"error": f"处理失败: {str(e)}"}

        return {"result": result}