# ToolHub Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 构建一个在线工具箱平台，提供 21 种开发工具，支持插件式扩展

**Architecture:** 前后端分离架构，Nginx 网关，Vue3 + Element Plus 前端，FastAPI + SQLite 后端，配置驱动工具渲染

**Tech Stack:** Vue3, Pinia, Element Plus, FastAPI, SQLAlchemy, aiosqlite, Docker

---

## File Structure

```
D:/ToolHub/
├── docker-compose.yml
├── deploy.sh
├── backup.sh
├── nginx/
│   └── nginx.conf
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── pyproject.toml
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       ├── config.py
│       ├── database.py
│       ├── api/
│       │   ├── __init__.py
│       │   ├── tools.py
│       │   ├── execute.py
│       │   └── categories.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── base.py
│       │   ├── registry.py
│       │   ├── executor.py
│       │   └── exceptions.py
│       ├── tools/
│       │   ├── __init__.py
│       │   ├── encoder/
│       │   │   ├── __init__.py
│       │   │   ├── base64.py
│       │   │   ├── url_encode.py
│       │   │   └── hash.py
│       │   ├── formatter/
│       │   │   ├── __init__.py
│       │   │   ├── json_formatter.py
│       │   │   ├── xml_formatter.py
│       │   │   ├── sql_formatter.py
│       │   │   └── html_formatter.py
│       │   ├── text/
│       │   │   ├── __init__.py
│       │   │   ├── regex_tester.py
│       │   │   ├── diff.py
│       │   │   └── csv_json.py
│       │   ├── developer/
│       │   │   ├── __init__.py
│       │   │   ├── jwt_decoder.py
│       │   │   ├── cron_parser.py
│       │   │   ├── url_parser.py
│       │   │   └── port_scanner.py
│       │   ├── converter/
│       │   │   ├── __init__.py
│       │   │   ├── timestamp.py
│       │   │   ├── color.py
│       │   │   ├── radix.py
│       │   │   └── uuid.py
│       │   └── generator/
│       │       ├── __init__.py
│       │       ├── qrcode.py
│       │       ├── captcha.py
│       │       └── password.py
│       ├── models/
│       │   ├── __init__.py
│       │   ├── tool.py
│       │   └── execution.py
│       └── schemas/
│           ├── __init__.py
│           ├── request.py
│           └── response.py
├── frontend/
│   ├── package.json
│   ├── vite.config.ts
│   ├── index.html
│   ├── Dockerfile
│   └── src/
│       ├── main.ts
│       ├── App.vue
│       ├── config/
│       │   └── tools.ts
│       ├── stores/
│       │   ├── toolStore.ts
│       │   └── categoryStore.ts
│       ├── composables/
│       │   ├── useTool.ts
│       │   └── useKeyboard.ts
│       ├── components/
│       │   ├── layout/
│       │   │   ├── AppHeader.vue
│       │   │   ├── ToolLayout.vue
│       │   │   └── ToolSidebar.vue
│       │   ├── tool/
│       │   │   ├── ToolPanel.vue
│       │   │   ├── ToolList.vue
│       │   │   ├── ToolItem.vue
│       │   │   ├── ActionBar.vue
│       │   │   └── ToolRenderer.vue
│       └── api/
│           └── index.ts
└── data/
    └── toolhub.db
```

---

## Phase 1: 后端核心 (后端 API + 核心机制)

### Task 1: 项目脚手架

**Files:**
- Create: `backend/pyproject.toml`
- Create: `backend/requirements.txt`
- Create: `backend/app/__init__.py`
- Create: `backend/app/config.py`
- Create: `backend/app/database.py`

- [ ] **Step 1: Create backend/pyproject.toml**

```toml
[project]
name = "toolhub"
version = "1.0.0"
description = "Online developer tools platform"
requires-python = ">=3.11"

[project.dependencies]
fastapi = "0.109.0"
uvicorn = { extras = ["standard"], version = "0.27.0" }
pydantic = "2.5.0"
sqlalchemy = "2.0.25"
aiosqlite = "0.19.0"
python-multipart = "0.0.6"

[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"
```

- [ ] **Step 2: Create backend/requirements.txt**

```
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic==2.5.0
sqlalchemy==2.0.25
aiosqlite==0.19.0
python-multipart==0.0.6
```

- [ ] **Step 3: Create backend/app/config.py**

```python
import os
from dataclasses import dataclass

@dataclass
class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///data/toolhub.db")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    CORS_ORIGINS: list[str] = os.getenv("CORS_ORIGINS", "http://localhost").split(",")
    APP_NAME: str = "ToolHub"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

settings = Settings()
```

- [ ] **Step 4: Create backend/app/database.py**

```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from app.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=settings.DEBUG)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

async def get_db():
    async with async_session() as session:
        yield session

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

- [ ] **Step 5: Create backend/app/__init__.py**

```python
# ToolHub Backend Application
```

- [ ] **Step 6: Commit**

```bash
cd D:/ToolHub
git add backend/pyproject.toml backend/requirements.txt backend/app/
git commit -m "feat: add backend project scaffold"
```

---

### Task 2: 核心基类与注册表

**Files:**
- Create: `backend/app/core/__init__.py`
- Create: `backend/app/core/base.py`
- Create: `backend/app/core/registry.py`
- Create: `backend/app/core/exceptions.py`
- Create: `backend/app/core/executor.py`

- [ ] **Step 1: Create backend/app/core/base.py**

```python
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from dataclasses import dataclass, field

@dataclass
class ToolMetadata:
    id: str
    name: str
    description: str
    category: str
    input_schema: Dict[str, Any] = field(default_factory=dict)
    output_schema: Dict[str, Any] = field(default_factory=dict)
    sync_execution: bool = True

class BaseTool(ABC):
    metadata: ToolMetadata

    @abstractmethod
    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """执行工具逻辑，返回结果字典"""
        pass

    def validate(self, params: Dict[str, Any]) -> Optional[str]:
        """验证输入参数，返回错误信息或 None"""
        return None
```

- [ ] **Step 2: Create backend/app/core/registry.py**

```python
from typing import Dict, List, Optional
from app.core.base import BaseTool, ToolMetadata

class ToolRegistry:
    _tools: Dict[str, BaseTool] = {}

    @classmethod
    def register(cls, tool: BaseTool) -> None:
        cls._tools[tool.metadata.id] = tool

    @classmethod
    def get(cls, tool_id: str) -> Optional[BaseTool]:
        return cls._tools.get(tool_id)

    @classmethod
    def list_all(cls) -> List[ToolMetadata]:
        return [tool.metadata for tool in cls._tools.values()]

    @classmethod
    def list_by_category(cls, category: str) -> List[ToolMetadata]:
        return [tool.metadata for tool in cls._tools.values()
                if tool.metadata.category == category]

    @classmethod
    def get_categories(cls) -> List[str]:
        return list(set(tool.metadata.category for tool in cls._tools.values()))

# 全局注册表实例
tool_registry = ToolRegistry()
```

- [ ] **Step 3: Create backend/app/core/exceptions.py**

```python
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
```

- [ ] **Step 4: Create backend/app/core/executor.py**

```python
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
```

- [ ] **Step 5: Create backend/app/core/__init__.py**

```python
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import ToolRegistry, tool_registry
from app.core.exceptions import ToolError, ToolNotFoundError, InvalidParamsError, ExecutionError
from app.core.executor import ToolExecutor

__all__ = [
    "BaseTool",
    "ToolMetadata",
    "ToolRegistry",
    "tool_registry",
    "ToolExecutor",
    "ToolError",
    "ToolNotFoundError",
    "InvalidParamsError",
    "ExecutionError",
]
```

- [ ] **Step 6: Commit**

```bash
git add backend/app/core/
git commit -m "feat: add core base classes and registry"
```

---

### Task 3: Pydantic 模型

**Files:**
- Create: `backend/app/schemas/__init__.py`
- Create: `backend/app/schemas/request.py`
- Create: `backend/app/schemas/response.py`

- [ ] **Step 1: Create backend/app/schemas/request.py**

```python
from pydantic import BaseModel
from typing import Any, Dict, Optional

class ExecuteRequest(BaseModel):
    params: Dict[str, Any] = {}
    options: Optional[Dict[str, Any]] = None
```

- [ ] **Step 2: Create backend/app/schemas/response.py**

```python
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
```

- [ ] **Step 3: Create backend/app/schemas/__init__.py**

```python
from app.schemas.request import ExecuteRequest
from app.schemas.response import APIResponse, ErrorInfo, success_response, error_response

__all__ = ["ExecuteRequest", "APIResponse", "ErrorInfo", "success_response", "error_response"]
```

- [ ] **Step 4: Commit**

```bash
git add backend/app/schemas/
git commit -m "feat: add Pydantic schemas"
```

---

### Task 4: API 路由

**Files:**
- Create: `backend/app/api/__init__.py`
- Create: `backend/app/api/tools.py`
- Create: `backend/app/api/execute.py`
- Create: `backend/app/api/categories.py`

- [ ] **Step 1: Create backend/app/api/tools.py**

```python
from fastapi import APIRouter
from app.core import tool_registry
from app.schemas import success_response

router = APIRouter(prefix="/tools", tags=["tools"])

@router.get("")
async def list_tools():
    """获取所有工具列表"""
    tools = tool_registry.list_all()
    return success_response(tools)

@router.get("/{tool_id}")
async def get_tool(tool_id: str):
    """获取工具详情"""
    tool = tool_registry.get(tool_id)
    if not tool:
        from app.schemas import error_response
        return error_response("TOOL_NOT_FOUND", f"工具不存在: {tool_id}")
    return success_response(tool.metadata)

@router.get("/{tool_id}/schema")
async def get_tool_schema(tool_id: str):
    """获取工具 schema"""
    tool = tool_registry.get(tool_id)
    if not tool:
        from app.schemas import error_response
        return error_response("TOOL_NOT_FOUND", f"工具不存在: {tool_id}")
    return success_response({
        "input_schema": tool.metadata.input_schema,
        "output_schema": tool.metadata.output_schema
    })
```

- [ ] **Step 2: Create backend/app/api/execute.py**

```python
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from app.core import ToolExecutor
from app.core.exceptions import ToolNotFoundError, InvalidParamsError, ExecutionError
from app.schemas import ExecuteRequest, success_response

router = APIRouter(tags=["execute"])

@router.post("/{tool_id}/execute")
async def execute_tool(tool_id: str, request: ExecuteRequest):
    """执行工具"""
    try:
        # 合并 params 和 options
        params = {**request.params, **(request.options or {})}
        result = ToolExecutor.execute(tool_id, params)
        return success_response(result)
    except ToolNotFoundError as e:
        return JSONResponse(
            status_code=404,
            content={"success": False, "error": {"code": e.code, "message": e.message}}
        )
    except InvalidParamsError as e:
        return JSONResponse(
            status_code=400,
            content={"success": False, "error": {"code": e.code, "message": e.message}}
        )
    except ExecutionError as e:
        return JSONResponse(
            status_code=500,
            content={"success": False, "error": {"code": e.code, "message": e.message}}
        )
```

- [ ] **Step 3: Create backend/app/api/categories.py**

```python
from fastapi import APIRouter
from app.core import tool_registry
from app.schemas import success_response

router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("")
async def list_categories():
    """获取所有分类"""
    categories = tool_registry.get_categories()
    # 构建分类信息（可根据需要扩展）
    category_names = {
        "encoder": "编码转换",
        "formatter": "格式化",
        "text": "文本处理",
        "developer": "开发工具",
        "converter": "转换器",
        "generator": "生成器",
    }
    result = [
        {"id": cat, "name": category_names.get(cat, cat)}
        for cat in categories
    ]
    return success_response(result)
```

- [ ] **Step 4: Create backend/app/api/__init__.py**

```python
from app.api import tools, execute, categories

router = tools.router
router.include_router(execute.router)
router.include_router(categories.router)
```

- [ ] **Step 5: Commit**

```bash
git add backend/app/api/
git commit -m "feat: add API routes"
```

---

### Task 5: FastAPI 主入口

**Files:**
- Create: `backend/app/main.py`
- Create: `backend/app/models/__init__.py`
- Create: `backend/app/models/tool.py`
- Create: `backend/app/models/execution.py`

- [ ] **Step 1: Create backend/app/main.py**

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from app.core.exceptions import ToolError
from app.api import router as api_router
from app.database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时初始化数据库
    await init_db()
    # 导入并注册所有工具
    from app.tools import *
    yield

app = FastAPI(
    title="ToolHub API",
    version="1.0.0",
    lifespan=lifespan
)

# 异常处理
@app.exception_handler(ToolError)
async def tool_error_handler(request: Request, exc: ToolError):
    status_map = {
        "TOOL_NOT_FOUND": 404,
        "INVALID_PARAMS": 400,
        "EXECUTION_ERROR": 500,
    }
    return JSONResponse(
        status_code=status_map.get(exc.code, 500),
        content={
            "success": False,
            "data": None,
            "error": {"code": exc.code, "message": exc.message}
        }
    )

# API 路由
app.include_router(api_router, prefix="/api/v1")

# 健康检查
@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "toolhub-backend"}
```

- [ ] **Step 2: Create backend/app/models/tool.py**

```python
from sqlalchemy import Column, String, Text, Boolean
from app.database import Base

class ToolModel(Base):
    __tablename__ = "tools"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    category = Column(String, nullable=False)
    input_schema = Column(Text)
    output_schema = Column(Text)
    is_active = Column(Boolean, default=True)
```

- [ ] **Step 3: Create backend/app/models/execution.py**

```python
from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from datetime import datetime
from app.database import Base

class ExecutionLog(Base):
    __tablename__ = "execution_logs"

    id = Column(Integer, primary_key=True)
    tool_id = Column(String, nullable=False)
    params = Column(Text)
    result = Column(Text)
    execution_time_ms = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
```

- [ ] **Step 4: Create backend/app/models/__init__.py**

```python
from app.models.tool import ToolModel
from app.models.execution import ExecutionLog

__all__ = ["ToolModel", "ExecutionLog"]
```

- [ ] **Step 5: Commit**

```bash
git add backend/app/main.py backend/app/models/
git commit -m "feat: add FastAPI main entry and models"
```

---

## Phase 2: 编码转换工具 (P0 核心工具)

### Task 6: Base64 工具

**Files:**
- Create: `backend/app/tools/__init__.py`
- Create: `backend/app/tools/encoder/__init__.py`
- Create: `backend/app/tools/encoder/base64.py`

- [ ] **Step 1: Create backend/app/tools/encoder/__init__.py**

```python
from app.tools.encoder.base64 import Base64Tool

__all__ = ["Base64Tool"]
```

- [ ] **Step 2: Create backend/app/tools/encoder/base64.py**

```python
import base64 as b64
from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class Base64Tool(BaseTool):
    metadata = ToolMetadata(
        id="base64",
        name="Base64 编码/解码",
        description="对字符串进行 Base64 编码或解码",
        category="encoder",
        input_schema={
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["encode", "decode"],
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
        action = params.get("action", "encode")
        content = params.get("content", "")

        try:
            if action == "encode":
                result = b64.b64encode(content.encode()).decode()
            else:
                # URL 安全模式
                result = b64.b64decode(content.encode()).decode()
        except Exception as e:
            return {"error": f"处理失败: {str(e)}"}

        return {"result": result}
```

- [ ] **Step 3: Create backend/app/tools/__init__.py**

```python
from app.tools.encoder import *
from app.tools.formatter import *
from app.tools.text import *
from app.tools.developer import *
from app.tools.converter import *
from app.tools.generator import *
```

- [ ] **Step 4: 测试验证**

Run: `cd D:/ToolHub/backend && python -c "from app.tools import *; from app.core import tool_registry; print([t.metadata.id for t in tool_registry.list_all()])"`
Expected: `['base64']`

- [ ] **Step 5: Commit**

```bash
git add backend/app/tools/
git commit -m "feat: add Base64 tool"
```

---

### Task 7: URL 编码工具

**Files:**
- Create: `backend/app/tools/encoder/url_encode.py`

- [ ] **Step 1: Create backend/app/tools/encoder/url_encode.py**

```python
import urllib.parse
from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class URLEncodeTool(BaseTool):
    metadata = ToolMetadata(
        id="url-encode",
        name="URL 编码/解码",
        description="对 URL 特殊字符进行编码或解码",
        category="encoder",
        input_schema={
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["encode", "decode"],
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
        action = params.get("action", "encode")
        content = params.get("content", "")

        try:
            if action == "encode":
                result = urllib.parse.quote(content)
            else:
                result = urllib.parse.unquote(content)
        except Exception as e:
            return {"error": f"处理失败: {str(e)}"}

        return {"result": result}
```

- [ ] **Step 2: Update encoder/__init__.py**

Add: `from app.tools.encoder.url_encode import URLEncodeTool`

- [ ] **Step 3: 测试验证**

Run: `cd D:/ToolHub/backend && python -c "from app.tools import *; print('url-encode' in [t.metadata.id for t in tool_registry.list_all()])"`
Expected: `True`

- [ ] **Step 4: Commit**

```bash
git add backend/app/tools/encoder/
git commit -m "feat: add URL encode tool"
```

---

### Task 8: Hash 工具

**Files:**
- Create: `backend/app/tools/encoder/hash.py`

- [ ] **Step 1: Create backend/app/tools/encoder/hash.py**

```python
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
```

- [ ] **Step 2: Update encoder/__init__.py**

Add: `from app.tools.encoder.hash import HashTool`

- [ ] **Step 3: Commit**

```bash
git add backend/app/tools/encoder/
git commit -m "feat: add Hash tool"
```

---

## Phase 3: 格式化工具

### Task 9: JSON 格式化工具

**Files:**
- Create: `backend/app/tools/formatter/__init__.py`
- Create: `backend/app/tools/formatter/json_formatter.py`

- [ ] **Step 1: Create backend/app/tools/formatter/__init__.py**

```python
from app.tools.formatter.json_formatter import JSONFormatterTool
from app.tools.formatter.xml_formatter import XMLFormatterTool
from app.tools.formatter.sql_formatter import SQLFormatterTool
from app.tools.formatter.html_formatter import HTMLFormatterTool

__all__ = ["JSONFormatterTool", "XMLFormatterTool", "SQLFormatterTool", "HTMLFormatterTool"]
```

- [ ] **Step 2: Create backend/app/tools/formatter/json_formatter.py**

```python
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

        return {"result": result}
```

- [ ] **Step 3: Commit**

```bash
git add backend/app/tools/formatter/
git commit -m "feat: add JSON formatter tool"
```

---

### Task 10: 其他格式化工具

**Files:**
- Create: `backend/app/tools/formatter/xml_formatter.py`
- Create: `backend/app/tools/formatter/sql_formatter.py`
- Create: `backend/app/tools/formatter/html_formatter.py`

- [ ] **Step 1: Create backend/app/tools/formatter/xml_formatter.py**

```python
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
```

- [ ] **Step 2: Create backend/app/tools/formatter/sql_formatter.py**

```python
from typing import Any, Dict, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class SQLFormatterTool(BaseTool):
    metadata = ToolMetadata(
        id="sql",
        name="SQL 格式化",
        description="格式化 SQL 查询语句（简单实现）",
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

        # 简单格式化：关键词大写、缩进
        keywords = ['SELECT', 'FROM', 'WHERE', 'AND', 'OR', 'JOIN', 'LEFT', 'RIGHT', 'INNER', 'OUTER', 'ON', 'ORDER BY', 'GROUP BY', 'HAVING', 'LIMIT', 'OFFSET', 'INSERT', 'UPDATE', 'DELETE', 'SET', 'VALUES', 'CREATE', 'TABLE', 'INDEX', 'DROP']

        result = content
        for kw in keywords:
            result = result.replace(kw.lower(), kw)

        # 简单缩进处理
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
```

- [ ] **Step 3: Create backend/app/tools/formatter/html_formatter.py**

```python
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
                # 简单格式化
                result = re.sub(r'>([^\n])', r'>\n\1', content)
                result = re.sub(r'>\s+<', '>\n<', result)
            else:
                # 压缩：移除空白和注释
                result = re.sub(r'\s+', ' ', content)
                result = re.sub(r'<!--.*?-->', '', result)
                result = re.sub(r'>\s+<', '><', result)

            result = result.strip()
        except Exception as e:
            return {"error": f"处理失败: {str(e)}"}

        return {"result": result}
```

- [ ] **Step 4: Commit**

```bash
git add backend/app/tools/formatter/
git commit -m "feat: add XML, SQL, HTML formatter tools"
```

---

## Phase 4: 前端核心

### Task 11: 前端脚手架

**Files:**
- Create: `frontend/package.json`
- Create: `frontend/vite.config.ts`
- Create: `frontend/index.html`
- Create: `frontend/tsconfig.json`
- Create: `frontend/src/main.ts`

- [ ] **Step 1: Create frontend/package.json**

```json
{
  "name": "toolhub-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vue-tsc && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "vue": "^3.4.0",
    "vue-router": "^4.2.0",
    "pinia": "^2.1.0",
    "element-plus": "^2.5.0",
    "axios": "^1.6.0",
    "@element-plus/icons-vue": "^2.3.0"
  },
  "devDependencies": {
    "@vitejs/plugin-vue": "^5.0.0",
    "typescript": "^5.3.0",
    "vite": "^5.0.0",
    "vue-tsc": "^1.8.0"
  }
}
```

- [ ] **Step 2: Create frontend/vite.config.ts**

```typescript
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src')
    }
  },
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  }
})
```

- [ ] **Step 3: Create frontend/tsconfig.json**

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "module": "ESNext",
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "preserve",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": ["src/**/*.ts", "src/**/*.d.ts", "src/**/*.tsx", "src/**/*.vue"],
  "references": [{ "path": "./tsconfig.node.json" }]
}
```

- [ ] **Step 4: Create frontend/index.html**

```html
<!DOCTYPE html>
<html lang="zh-CN">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>ToolHub</title>
  </head>
  <body>
    <div id="app"></div>
    <script type="module" src="/src/main.ts"></script>
  </body>
</html>
```

- [ ] **Step 5: Create frontend/src/main.ts**

```typescript
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import * as ElementPlusIcons from '@element-plus/icons-vue'
import App from './App.vue'

const app = createApp(App)
const pinia = createPinia()

// 注册所有图标
for (const [key, component] of Object.entries(ElementPlusIcons)) {
  app.component(key, component)
}

app.use(pinia)
app.use(ElementPlus)
app.mount('#app')
```

- [ ] **Step 6: Commit**

```bash
git add frontend/package.json frontend/vite.config.ts frontend/index.html frontend/tsconfig.json frontend/src/
git commit -m "feat: add frontend scaffold"
```

---

### Task 12: 前端 API 与状态管理

**Files:**
- Create: `frontend/src/api/index.ts`
- Create: `frontend/src/stores/toolStore.ts`
- Create: `frontend/src/stores/categoryStore.ts`
- Create: `frontend/src/config/tools.ts`

- [ ] **Step 1: Create frontend/src/api/index.ts**

```typescript
import axios from 'axios'
import { ref } from 'vue'

const api = axios.create({
  baseURL: '/api/v1',
  timeout: 30000
})

export const isLoading = ref(false)

api.interceptors.request.use((config) => {
  isLoading.value = true
  return config
})

api.interceptors.response.use(
  (response) => {
    isLoading.value = false
    return response.data
  },
  (error) => {
    isLoading.value = false
    return Promise.reject(error)
  }
)

export interface Tool {
  id: string
  name: string
  description: string
  category: string
  input_schema: any
  output_schema: any
}

export interface Category {
  id: string
  name: string
}

export const apiClient = {
  getTools: () => api.get<{ success: boolean; data: Tool[] }>('/tools'),
  getTool: (id: string) => api.get<{ success: boolean; data: Tool }>(`/tools/${id}`),
  getCategories: () => api.get<{ success: boolean; data: Category[] }>('/categories'),
  execute: (toolId: string, params: any, options?: any) =>
    api.post<{ success: boolean; data: { output: any; execution_time_ms: number } }>(
      `/tools/${toolId}/execute`,
      { params, options }
    )
}

export default apiClient
```

- [ ] **Step 2: Create frontend/src/stores/toolStore.ts**

```typescript
import { defineStore } from 'pinia'
import { ref, computed, watch } from 'vue'
import { apiClient, type Tool } from '@/api'

export const useToolStore = defineStore('tool', () => {
  const currentToolId = ref<string | null>(null)
  const currentTool = ref<Tool | null>(null)
  // 使用 Record 存储动态表单数据，而非固定 input
  const formData = ref<Record<string, any>>({})
  const outputValue = ref<any>(null)
  const isProcessing = ref(false)
  const error = ref<string | null>(null)
  const executionTime = ref<number | null>(null)

  // 当前工具变更时，初始化 formData
  watch(currentToolId, async (toolId) => {
    if (toolId) {
      currentTool.value = categoryStore.allTools.find(t => t.id === toolId) || null
      // 根据 input_schema 初始化表单数据
      if (currentTool.value?.input_schema?.properties) {
        const props = currentTool.value.input_schema.properties
        const newFormData: Record<string, any> = {}
        for (const [key, prop] of Object.entries(props)) {
          newFormData[key] = (prop as any).default ?? null
        }
        formData.value = newFormData
      } else {
        formData.value = { content: '' }
      }
    } else {
      currentTool.value = null
      formData.value = {}
    }
    outputValue.value = null
    error.value = null
    executionTime.value = null
  })

  async function process() {
    if (!currentToolId.value || Object.keys(formData.value).length === 0) return

    isProcessing.value = true
    error.value = null

    try {
      // 使用 formData 作为 params，而非硬编码的 { input: ... }
      const response = await apiClient.execute(currentToolId.value, formData.value)
      if (response.success) {
        outputValue.value = response.data.output
        executionTime.value = response.data.execution_time_ms
      }
    } catch (e: any) {
      error.value = e.response?.data?.error?.message || '处理失败'
    } finally {
      isProcessing.value = false
    }
  }

  function clear() {
    // 重置为默认值
    if (currentTool.value?.input_schema?.properties) {
      const props = currentTool.value.input_schema.properties
      for (const [key, prop] of Object.entries(props)) {
        formData.value[key] = (prop as any).default ?? null
      }
    }
    outputValue.value = null
    error.value = null
    executionTime.value = null
  }

  function swap() {
    if (outputValue.value !== null) {
      formData.value = { content: outputValue.value }
      outputValue.value = null
    }
  }

  function selectTool(toolId: string) {
    currentToolId.value = toolId
  }

  return {
    currentToolId,
    currentTool,
    formData,
    outputValue,
    isProcessing,
    error,
    executionTime,
    process,
    clear,
    swap,
    selectTool
  }
})

// 导入 categoryStore 用于获取工具列表
import { useCategoryStore } from './categoryStore'
const categoryStore = useCategoryStore()
```

- [ ] **Step 3: Create frontend/src/stores/categoryStore.ts**

```typescript
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { apiClient, type Tool, type Category } from '@/api'

export const useCategoryStore = defineStore('category', () => {
  const categories = ref<Category[]>([])
  const currentCategoryId = ref<string | null>(null)
  const searchQuery = ref('')
  const allTools = ref<Tool[]>([])

  const filteredTools = computed(() => {
    let tools = allTools.value

    if (currentCategoryId.value) {
      tools = tools.filter(t => t.category === currentCategoryId.value)
    }

    if (searchQuery.value) {
      const q = searchQuery.value.toLowerCase()
      tools = tools.filter(t =>
        t.name.toLowerCase().includes(q) ||
        t.description.toLowerCase().includes(q)
      )
    }

    return tools
  })

  async function fetchCategories() {
    try {
      const response = await apiClient.getCategories()
      if (response.success) {
        categories.value = response.data
      }
    } catch (e) {
      console.error('Failed to fetch categories:', e)
    }
  }

  async function fetchTools() {
    try {
      const response = await apiClient.getTools()
      if (response.success) {
        allTools.value = response.data
      }
    } catch (e) {
      console.error('Failed to fetch tools:', e)
    }
  }

  function selectCategory(categoryId: string | null) {
    currentCategoryId.value = categoryId
    searchQuery.value = ''
  }

  return {
    categories,
    currentCategoryId,
    searchQuery,
    allTools,
    filteredTools,
    fetchCategories,
    fetchTools,
    selectCategory
  }
})
```

- [ ] **Step 4: Commit**

```bash
git add frontend/src/api frontend/src/stores frontend/src/config/
git commit -m "feat: add API client and stores"
```

---

### Task 13: 前端布局组件

**Files:**
- Create: `frontend/src/App.vue`
- Create: `frontend/src/components/layout/AppHeader.vue`
- Create: `frontend/src/components/layout/ToolLayout.vue`
- Create: `frontend/src/components/layout/ToolSidebar.vue`

- [ ] **Step 1: Create frontend/src/App.vue**

```vue
<template>
  <div class="app">
    <ToolLayout />
  </div>
</template>

<script setup lang="ts">
import ToolLayout from '@/components/layout/ToolLayout.vue'
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

:root {
  --bg-primary: #1e1e1e;
  --bg-secondary: #252526;
  --bg-tertiary: #2d2d2d;
  --text-primary: #ffffff;
  --text-secondary: #cccccc;
  --text-muted: #808080;
  --accent: #007acc;
  --border: #3c3c3c;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background-color: var(--bg-primary);
  color: var(--text-primary);
}

.app {
  min-height: 100vh;
}
</style>
```

- [ ] **Step 2: Create frontend/src/components/layout/AppHeader.vue**

```vue
<template>
  <header class="app-header">
    <div class="header-left">
      <span class="logo">ToolHub</span>
    </div>
    <div class="header-center">
      <el-dropdown trigger="click" @command="handleCategoryChange">
        <button class="category-trigger">
          <span>{{ currentCategoryName }}</span>
          <el-icon><ArrowDown /></el-icon>
        </button>
        <template #dropdown>
          <el-dropdown-menu>
            <el-dropdown-item command="">全部分类</el-dropdown-item>
            <el-dropdown-item
              v-for="cat in categoryStore.categories"
              :key="cat.id"
              :command="cat.id"
            >
              {{ cat.name }}
            </el-dropdown-item>
          </el-dropdown-menu>
        </template>
      </el-dropdown>
    </div>
    <div class="header-right">
      <!-- 占位 -->
    </div>
  </header>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { ArrowDown } from '@element-plus/icons-vue'
import { useCategoryStore } from '@/stores/categoryStore'

const categoryStore = useCategoryStore()

const currentCategoryName = computed(() => {
  if (!categoryStore.currentCategoryId) return '全部分类'
  const cat = categoryStore.categories.find(c => c.id === categoryStore.currentCategoryId)
  return cat?.name || '全部分类'
})

function handleCategoryChange(categoryId: string) {
  categoryStore.selectCategory(categoryId || null)
}
</script>

<style scoped>
.app-header {
  height: 48px;
  background: var(--bg-secondary);
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
}

.header-left .logo {
  font-size: 16px;
  font-weight: 600;
  color: var(--accent);
}

.category-trigger {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--text-primary);
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
}

.category-trigger:hover {
  border-color: var(--accent);
}
</style>
```

- [ ] **Step 3: Create frontend/src/components/layout/ToolLayout.vue**

```vue
<template>
  <div class="tool-layout">
    <AppHeader />
    <div class="layout-body">
      <ToolSidebar />
      <main class="main-content">
        <ToolPanel />
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import AppHeader from './AppHeader.vue'
import ToolSidebar from './ToolSidebar.vue'
import ToolPanel from '@/components/tool/ToolPanel.vue'
import { onMounted } from 'vue'
import { useCategoryStore } from '@/stores/categoryStore'

const categoryStore = useCategoryStore()

onMounted(async () => {
  await categoryStore.fetchCategories()
  await categoryStore.fetchTools()
})
</script>

<style scoped>
.tool-layout {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.layout-body {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.main-content {
  flex: 1;
  overflow: auto;
  background: var(--bg-primary);
}
</style>
```

- [ ] **Step 4: Create frontend/src/components/layout/ToolSidebar.vue**

```vue
<template>
  <aside class="tool-sidebar">
    <div class="search-box">
      <el-input
        v-model="categoryStore.searchQuery"
        placeholder="搜索工具..."
        :prefix-icon="Search"
        clearable
      />
    </div>
    <div class="tool-list">
      <el-scrollbar>
        <div
          v-for="tool in categoryStore.filteredTools"
          :key="tool.id"
          class="tool-item"
          :class="{ active: tool.id === toolStore.currentToolId }"
          @click="toolStore.selectTool(tool.id)"
        >
          <div class="tool-name">{{ tool.name }}</div>
          <div class="tool-desc">{{ tool.description }}</div>
        </div>
      </el-scrollbar>
    </div>
  </aside>
</template>

<script setup lang="ts">
import { Search } from '@element-plus/icons-vue'
import { useToolStore } from '@/stores/toolStore'
import { useCategoryStore } from '@/stores/categoryStore'

const toolStore = useToolStore()
const categoryStore = useCategoryStore()
</script>

<style scoped>
.tool-sidebar {
  width: 240px;
  background: var(--bg-secondary);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
}

.search-box {
  padding: 12px;
  border-bottom: 1px solid var(--border);
}

.tool-list {
  flex: 1;
  overflow: hidden;
}

.tool-item {
  padding: 12px 16px;
  cursor: pointer;
  border-bottom: 1px solid var(--border);
  transition: background 0.2s;
}

.tool-item:hover {
  background: var(--bg-tertiary);
}

.tool-item.active {
  background: var(--accent);
}

.tool-name {
  font-size: 14px;
  color: var(--text-primary);
  margin-bottom: 4px;
}

.tool-desc {
  font-size: 12px;
  color: var(--text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.tool-item.active .tool-desc {
  color: rgba(255, 255, 255, 0.8);
}
</style>
```

- [ ] **Step 5: Commit**

```bash
git add frontend/src/App.vue frontend/src/components/layout/
git commit -m "feat: add layout components"
```

---

### Task 14: 工具面板组件

**Files:**
- Create: `frontend/src/components/tool/ToolPanel.vue`
- Create: `frontend/src/components/tool/ActionBar.vue`

- [ ] **Step 1: Create frontend/src/components/tool/ToolPanel.vue**

```vue
<template>
  <div class="tool-panel">
    <div class="panel-empty" v-if="!toolStore.currentToolId">
      <el-icon :size="48"><Tool /></el-icon>
      <p>选择一个工具开始使用</p>
    </div>

    <template v-else>
      <!-- 动态表单渲染 -->
      <ToolRenderer />

      <div class="action-section">
        <ActionBar />
      </div>

      <div class="output-section" v-if="toolStore.outputValue">
        <div class="section-header">
          <span>输出</span>
          <div class="output-info">
            <span class="exec-time" v-if="toolStore.executionTime">
              {{ toolStore.executionTime }}ms
            </span>
            <el-button text size="small" @click="copyOutput">
              <el-icon><Copy /></el-icon> 复制
            </el-button>
          </div>
        </div>
        <el-input
          :model-value="typeof toolStore.outputValue === 'object' ? JSON.stringify(toolStore.outputValue, null, 2) : toolStore.outputValue"
          type="textarea"
          :rows="10"
          readonly
        />
      </div>

      <el-alert
        v-if="toolStore.error"
        type="error"
        :title="toolStore.error"
        :closable="false"
        class="error-alert"
      />
    </template>
  </div>
</template>

<script setup lang="ts">
import { Tool, Copy } from '@element-plus/icons-vue'
import { useToolStore } from '@/stores/toolStore'
import ActionBar from './ActionBar.vue'
import ToolRenderer from './ToolRenderer.vue'
import { ElMessage } from 'element-plus'

const toolStore = useToolStore()

function copyOutput() {
  if (toolStore.outputValue) {
    const text = typeof toolStore.outputValue === 'object'
      ? JSON.stringify(toolStore.outputValue)
      : toolStore.outputValue
    navigator.clipboard.writeText(text)
    ElMessage.success('已复制到剪贴板')
  }
}
</script>

<style scoped>
.tool-panel {
  padding: 24px;
  height: 100%;
  overflow: auto;
}

.panel-empty {
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: var(--text-muted);
  gap: 16px;
}

.input-section,
.output-section {
  margin-bottom: 16px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
  font-size: 14px;
  color: var(--text-secondary);
}

.output-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.exec-time {
  font-size: 12px;
  color: var(--text-muted);
}

.action-section {
  display: flex;
  justify-content: center;
  margin: 24px 0;
}

.error-alert {
  margin-top: 16px;
}
</style>
```

- [ ] **Step 2: Create frontend/src/components/tool/ActionBar.vue**

```vue
<template>
  <div class="action-bar">
    <el-button @click="toolStore.swap" :disabled="!toolStore.outputValue">
      <el-icon><Swap /></el-icon>
      交换
    </el-button>
    <el-button @click="toolStore.clear">
      <el-icon><Delete /></el-icon>
      清空
    </el-button>
    <el-button type="primary" @click="toolStore.process" :loading="toolStore.isProcessing">
      <el-icon v-if="!toolStore.isProcessing"><VideoPlay /></el-icon>
      执行
    </el-button>
  </div>
</template>

<script setup lang="ts">
import { Swap, Delete, VideoPlay } from '@element-plus/icons-vue'
import { useToolStore } from '@/stores/toolStore'

const toolStore = useToolStore()
</script>

<style scoped>
.action-bar {
  display: flex;
  gap: 12px;
}
</style>
```

- [ ] **Step 3: Commit**

```bash
git add frontend/src/components/tool/
git commit -m "feat: add tool panel and action bar"
```

---

### Task 16: ToolRenderer 动态表单渲染

**Files:**
- Create: `frontend/src/components/tool/ToolRenderer.vue`
- Create: `frontend/src/components/inputs/TextInput.vue`
- Create: `frontend/src/components/inputs/SelectInput.vue`
- Create: `frontend/src/components/inputs/NumberInput.vue`

- [ ] **Step 1: Create frontend/src/components/tool/ToolRenderer.vue**

```vue
<template>
  <div class="tool-renderer" v-if="toolStore.currentTool">
    <template v-for="(config, key) in inputSchema.properties" :key="key">
      <div class="form-field">
        <label class="field-label">{{ config.description || key }}</label>

        <!-- Select 下拉 -->
        <el-select
          v-if="config.enum"
          v-model="toolStore.formData[key]"
          placeholder="请选择"
        >
          <el-option
            v-for="opt in config.enum"
            :key="opt"
            :label="opt"
            :value="opt"
          />
        </el-select>

        <!-- Number 数字 -->
        <el-input-number
          v-else-if="config.type === 'integer'"
          v-model="toolStore.formData[key]"
          :min="config.minimum || 0"
          :max="config.maximum || 9999"
        />

        <!-- Textarea 多行文本 -->
        <el-input
          v-else
          v-model="toolStore.formData[key]"
          type="textarea"
          :rows="6"
          :placeholder="config.description || '请输入...'"
        />
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useToolStore } from '@/stores/toolStore'

const toolStore = useToolStore()

const inputSchema = computed(() => {
  return toolStore.currentTool?.input_schema || { properties: {} }
})
</script>

<style scoped>
.tool-renderer {
  margin-bottom: 16px;
}

.form-field {
  margin-bottom: 16px;
}

.field-label {
  display: block;
  margin-bottom: 8px;
  font-size: 14px;
  color: var(--text-secondary);
}

.el-select,
.el-input-number,
.el-input {
  width: 100%;
}
</style>
```

- [ ] **Step 2: Commit**

```bash
git add frontend/src/components/tool/ToolRenderer.vue
git commit -m "feat: add ToolRenderer dynamic form rendering"
```

---

## Phase 5: 部署配置

### Task 15: Docker 部署

**Files:**
- Create: `docker-compose.yml`
- Create: `deploy.sh`
- Create: `backup.sh`
- Create: `nginx/nginx.conf`
- Create: `backend/Dockerfile`
- Create: `frontend/Dockerfile`
- Create: `frontend/nginx.conf`

- [ ] **Step 1: Create docker-compose.yml**

```yaml
version: '3.8'

services:
  nginx:
    image: nginx:alpine
    container_name: toolhub-nginx
    ports:
      - "80:80"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./frontend/dist:/usr/share/nginx/html:ro
    depends_on:
      - backend
    restart: unless-stopped
    networks:
      - toolhub-net

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: toolhub-backend
    expose:
      - "8000"
    volumes:
      - ./data:/app/data
    environment:
      - DATABASE_URL=sqlite+aiosqlite:///data/toolhub.db
      - LOG_LEVEL=INFO
    restart: unless-stopped
    networks:
      - toolhub-net

networks:
  toolhub-net:
    driver: bridge
```

- [ ] **Step 2: Create backend/Dockerfile**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

- [ ] **Step 3: Create frontend/Dockerfile**

```dockerfile
FROM node:18-alpine as build

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

- [ ] **Step 4: Create frontend/nginx.conf**

```nginx
server {
    listen 80;
    server_name localhost;
    root /usr/share/nginx/html;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api/ {
        proxy_pass http://backend:8000/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

- [ ] **Step 5: Create nginx/nginx.conf**

```nginx
worker_processes auto;
error_log /var/log/nginx/error.log warn;
pid /var/run/nginx.pid;

events {
    worker_connections 1024;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    log_format main '$remote_addr - $remote_user [$time_local] "$request" '
                    '$status $body_bytes_sent "$http_referer" '
                    '"$http_user_agent" "$http_x_forwarded_for"';

    access_log /var/log/nginx/access.log main;
    sendfile on;
    keepalive_timeout 65;
    gzip on;

    server {
        listen 80;
        server_name localhost;

        root /usr/share/nginx/html;
        index index.html;

        location / {
            try_files $uri $uri/ /index.html;
        }

        location /api/ {
            proxy_pass http://backend:8000/;
            proxy_http_version 1.1;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_read_timeout 300;
        }

        location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2)$ {
            expires 1y;
            add_header Cache-Control "public, immutable";
        }
    }
}
```

- [ ] **Step 6: Create deploy.sh**

```bash
#!/bin/bash
set -e

echo "=========================================="
echo "  ToolHub 一键部署"
echo "=========================================="

check_docker() {
    echo -e "\n[1/4] 检查 Docker 环境..."
    if ! command -v docker &> /dev/null; then
        echo "错误: Docker 未安装"
        exit 1
    fi
    if ! docker compose version &> /dev/null; then
        echo "错误: Docker Compose 未安装"
        exit 1
    fi
    echo "Docker 环境检查通过"
}

build_and_start() {
    echo -e "\n[2/4] 构建并启动容器..."
    docker compose up -d --build
    echo "容器启动完成"
}

verify() {
    echo -e "\n[3/4] 验证部署..."
    sleep 5
    if curl -s http://localhost/api/health &> /dev/null; then
        echo "部署成功! 访问 http://your-server-ip"
    else
        echo "警告: 健康检查未通过"
        docker compose logs
    fi
}

main() {
    check_docker
    build_and_start
    verify
}

main "$@"
```

- [ ] **Step 7: Create backup.sh**

```bash
#!/bin/bash
BACKUP_DIR="./backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
DB_FILE="./data/toolhub.db"

mkdir -p $BACKUP_DIR

if [ -f "$DB_FILE" ]; then
    cp $DB_FILE "$BACKUP_DIR/toolhub_${TIMESTAMP}.db"
    echo "备份完成: $BACKUP_DIR/toolhub_${TIMESTAMP}.db"
    find $BACKUP_DIR -name "toolhub_*.db" -mtime +30 -delete
    echo "保留最近 30 天备份"
else
    echo "数据库文件不存在，跳过备份"
fi
```

- [ ] **Step 8: Commit**

```bash
git add docker-compose.yml deploy.sh backup.sh nginx/ backend/Dockerfile frontend/Dockerfile frontend/nginx.conf
git commit -m "feat: add Docker deployment configuration"
```

---

## Implementation Complete

### Summary

| Phase | Tasks | Description |
|-------|-------|-------------|
| 1 | 1-5 | 后端核心：脚手架、基类、API路由、FastAPI入口 |
| 2 | 6-8 | 编码工具：Base64、URL编码、Hash |
| 3 | 9-10 | 格式化工具：JSON、XML、SQL、HTML |
| 4 | 11-14, 16 | 前端：脚手架、API、状态、布局、ToolRenderer动态表单 |
| 5 | 15 | 部署：Docker Compose、Nginx、一键部署 |

### Next Tools to Implement

剩余工具（按优先级）：
- **converter**: timestamp, color, radix, uuid
- **text**: regex, diff, csv-json
- **developer**: jwt, cron, url-parse, port-scan
- **generator**: qrcode, captcha, password

---

**Plan complete and saved to `docs/superpowers/plans/2026-05-15-toolhub-implementation.md`.**

Two execution options:

**1. Subagent-Driven (recommended)** - I dispatch a fresh subagent per task, review between tasks, fast iteration

**2. Inline Execution** - Execute tasks in this session using executing-plans, batch execution with checkpoints

Which approach?