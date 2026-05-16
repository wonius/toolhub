from pydantic import BaseModel
from typing import Any, Optional
from datetime import datetime

class ErrorInfo(BaseModel):
    code: str
    message: str
    details: Optional[Any] = None

class APIResponse(BaseModel):
    success: bool
    data: Optional[Any] = None
    error: Optional[ErrorInfo] = None
    timestamp: str = ""

    def __init__(self, **data):
        if "timestamp" not in data:
            data["timestamp"] = datetime.utcnow().isoformat() + "Z"
        super().__init__(**data)

def success_response(data: Any) -> APIResponse:
    return APIResponse(success=True, data=data, error=None)

def error_response(code: str, message: str, details: Any = None) -> APIResponse:
    return APIResponse(
        success=False,
        data=None,
        error=ErrorInfo(code=code, message=message, details=details)
    )