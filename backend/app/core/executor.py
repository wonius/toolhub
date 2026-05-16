import time
from typing import Dict, Any
from app.core.registry import ToolRegistry
from app.core.exceptions import ToolNotFoundError, InvalidParamsError, ExecutionError

class ToolExecutor:
    @staticmethod
    def execute(tool_id: str, params: Dict[str, Any]) -> Dict[str, Any]:
        tool = ToolRegistry.get(tool_id)
        if not tool:
            raise ToolNotFoundError(tool_id)

        if error := tool.validate(params):
            raise InvalidParamsError(error)

        start = time.perf_counter()
        try:
            result = tool.execute(params)
        except Exception as e:
            raise ExecutionError(f"执行失败: {str(e)}")

        elapsed_ms = (time.perf_counter() - start) * 1000
        return {
            "output": result,
            "execution_time_ms": round(elapsed_ms, 2)
        }
