from pydantic import BaseModel
from typing import Any, Dict, Optional

class ExecuteRequest(BaseModel):
    params: Dict[str, Any] = {}
    options: Optional[Dict[str, Any]] = None