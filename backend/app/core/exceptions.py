class ToolError(Exception):
    code: str = "TOOL_ERROR"
    message: str = "工具错误"

class ToolNotFoundError(ToolError):
    code = "TOOL_NOT_FOUND"
    message = "工具不存在"

class InvalidParamsError(ToolError):
    code = "INVALID_PARAMS"
    message = "参数无效"

class ExecutionError(ToolError):
    code = "EXECUTION_ERROR"
    message = "工具执行失败"
