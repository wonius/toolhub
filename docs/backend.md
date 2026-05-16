# 后端架构设计

## 1. 项目结构

```
ToolHub/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI 入口
│   ├── config.py               # 应用配置
│   ├── database.py             # SQLite 连接管理
│   │
│   ├── api/                    # API 路由层
│   │   ├── __init__.py
│   │   ├── tools.py            # 工具相关接口
│   │   ├── execute.py          # 工具执行接口
│   │   └── categories.py        # 分类接口
│   │
│   ├── core/                   # 核心模块
│   │   ├── __init__.py
│   │   ├── base.py             # BaseTool 基类
│   │   ├── registry.py         # 工具注册表
│   │   └── executor.py         # 工具执行器
│   │
│   ├── tools/                  # 内置工具实现
│   │   ├── __init__.py
│   │   ├── text/               # 文本处理
│   │   │   ├── formatter.py    # 格式化
│   │   │   ├── compressor.py   # 压缩
│   │   │   └── diff.py          # 对比
│   │   ├── crypto/             # 加密解密
│   │   │   ├── base64.py
│   │   │   ├── url_encode.py
│   │   │   ├── aes.py
│   │   │   └── hash.py
│   │   ├── converter/          # 转换工具
│   │   │   ├── timestamp.py
│   │   │   ├── color.py
│   │   │   └── encoding.py
│   │   └── dev/                # 开发工具
│   │       ├── cron.py
│   │       ├── uuid.py
│   │       └── jwt.py
│   │
│   ├── models/                 # 数据模型
│   │   ├── __init__.py
│   │   ├── tool.py             # 工具实体
│   │   └── category.py         # 分类实体
│   │
│   └── schemas/                # Pydantic 模型
│       ├── __init__.py
│       ├── request.py          # 请求模型
│       └── response.py         # 响应模型
│
├── tests/                      # 测试
├── docs/                       # 文档
├── pyproject.toml
└── requirements.txt
```

### 目录职责

| 目录 | 职责 |
|------|------|
| `app/api/` | API 路由，接收 HTTP 请求 |
| `app/core/` | 工具注册与执行核心逻辑 |
| `app/tools/` | 具体工具实现（文本、加密、转换、开发） |
| `app/models/` | SQLite 数据模型 |
| `app/schemas/` | Pydantic 请求/响应模型 |

## 2. 工具注册机制

### 2.1 基类定义

```python
# app/core/base.py
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from dataclasses import dataclass

@dataclass
class ToolMetadata:
    id: str                           # 唯一标识 "base64-encode"
    name: str                         # 显示名称 "Base64 编码"
    description: str                  # 功能描述
    category: str                     # 分类 "crypto"
    input_schema: Dict[str, Any]      # 输入参数 JSON Schema
    output_schema: Dict[str, Any]     # 输出结果 Schema
    sync_execution: bool = True       # 是否同步执行

class BaseTool(ABC):
    metadata: ToolMetadata

    @abstractmethod
    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """执行工具，返回结果"""
        pass

    def validate(self, params: Dict[str, Any]) -> Optional[str]:
        """验证输入参数，返回错误信息或 None"""
        return None
```

### 2.2 注册表

```python
# app/core/registry.py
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
```

### 2.3 注册工具（装饰器方式）

```python
# app/tools/crypto/base64.py
from app.core.base import BaseTool, ToolMetadata, tool_registry

@tool_registry.register
class Base64EncodeTool(BaseTool):
    metadata = ToolMetadata(
        id="base64-encode",
        name="Base64 编码",
        description="将文本编码为 Base64 格式",
        category="crypto",
        input_schema={
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "输入文本"}
            },
            "required": ["text"]
        },
        output_schema={
            "type": "object",
            "properties": {
                "result": {"type": "string"}
            }
        },
        sync_execution=True
    )

    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        import base64
        text = params.get("text", "")
        encoded = base64.b64encode(text.encode()).decode()
        return {"result": encoded}

    def validate(self, params: Dict[str, Any]) -> Optional[str]:
        if not params.get("text"):
            return "输入文本不能为空"
        return None
```

### 2.4 工具初始化

```python
# app/tools/__init__.py
# 自动导入所有工具模块，触发注册
from app.tools.text import *
from app.tools.crypto import *
from app.tools.converter import *
from app.tools.dev import *
```

## 3. API 设计

### 3.1 工具列表

```
GET /api/v1/tools

Response 200:
{
  "success": true,
  "data": [
    {
      "id": "base64-encode",
      "name": "Base64 编码",
      "description": "将文本编码为 Base64 格式",
      "category": "crypto",
      "input_schema": {...},
      "output_schema": {...}
    }
  ]
}
```

### 3.2 分类列表

```
GET /api/v1/categories

Response 200:
{
  "success": true,
  "data": [
    {"id": "text", "name": "文本处理", "count": 3},
    {"id": "crypto", "name": "加密解密", "count": 4},
    {"id": "converter", "name": "转换工具", "count": 3},
    {"id": "dev", "name": "开发工具", "count": 3}
  ]
}
```

### 3.3 分类下的工具

```
GET /api/v1/categories/{category}/tools

Response 200:
{
  "success": true,
  "data": [
    {"id": "base64-encode", "name": "Base64 编码", ...},
    {"id": "base64-decode", "name": "Base64 解码", ...}
  ]
}
```

### 3.4 工具执行

```
POST /api/v1/tools/{tool_id}/execute

Request:
{
  "params": {
    "text": "Hello World"
  }
}

Response 200:
{
  "success": true,
  "data": {
    "result": "SGVsbG8gV29ybGQ="
  },
  "execution_time_ms": 1.2
}

Response 400 (参数错误):
{
  "success": false,
  "error": {
    "code": "INVALID_PARAMS",
    "message": "输入文本不能为空"
  }
}

Response 404 (工具不存在):
{
  "success": false,
  "error": {
    "code": "TOOL_NOT_FOUND",
    "message": "工具不存在: unknown-tool"
  }
}

Response 500 (执行错误):
{
  "success": false,
  "error": {
    "code": "EXECUTION_ERROR",
    "message": "工具执行失败: ..."
  }
}
```

## 4. 工具执行模型

### 4.1 执行器

```python
# app/core/executor.py
import time
from typing import Dict, Any, Optional
from app.core.registry import ToolRegistry

class ToolExecutor:
    @staticmethod
    def execute(tool_id: str, params: Dict[str, Any]) -> Dict[str, Any]:
        tool = ToolRegistry.get(tool_id)
        if not tool:
            raise ToolNotFoundError(tool_id)

        # 参数验证
        if error := tool.validate(params):
            raise InvalidParamsError(error)

        # 计时
        start = time.perf_counter()

        # 执行
        result = tool.execute(params)

        # 计算耗时
        elapsed_ms = (time.perf_counter() - start) * 1000

        return {
            "result": result,
            "execution_time_ms": round(elapsed_ms, 2)
        }
```

### 4.2 同步执行流程

```
请求 → 路由 → 参数验证 → 查找工具 → 执行工具 → 格式化响应 → 返回
```

### 4.3 响应格式

```python
# app/schemas/response.py
from pydantic import BaseModel
from typing import Any, Optional

class APIResponse(BaseModel):
    success: bool
    data: Optional[Any] = None
    error: Optional[ErrorInfo] = None
    execution_time_ms: Optional[float] = None

class ErrorInfo(BaseModel):
    code: str
    message: str
```

## 5. 插件架构

### 5.1 插件接入流程

添加新工具只需两步：

1. **后端：继承 BaseTool 实现工具类**

```python
# app/tools/crypto/my_tool.py
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class MyCryptoTool(BaseTool):
    metadata = ToolMetadata(
        id="my-crypto",
        name="我的加密工具",
        description="这是一个自定义加密工具",
        category="crypto",
        input_schema={...},
        output_schema={...}
    )

    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        # 实现逻辑
        return {"result": "..."}
```

2. **前端：配置工具展示**

前端通过 `/api/v1/tools` 获取工具元数据，自动渲染界面。

### 5.2 工具分类配置

```python
# app/config.py
CATEGORIES = {
    "text": {"name": "文本处理", "icon": "text-icon"},
    "crypto": {"name": "加密解密", "icon": "lock-icon"},
    "converter": {"name": "转换工具", "icon": "swap-icon"},
    "dev": {"name": "开发工具", "icon": "code-icon"},
}
```

## 6. 错误处理

### 6.1 异常定义

```python
# app/core/exceptions.py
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

### 6.2 全局异常处理

```python
# app/main.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.exceptions import ToolError

app = FastAPI()

@app.exception_handler(ToolError)
async def tool_error_handler(request: Request, exc: ToolError):
    return JSONResponse(
        status_code={
            "TOOL_NOT_FOUND": 404,
            "INVALID_PARAMS": 400,
            "EXECUTION_ERROR": 500,
        }.get(exc.code, 500),
        content={
            "success": False,
            "error": {
                "code": exc.code,
                "message": exc.message
            }
        }
    )
```

### 6.3 错误码规范

| 错误码 | HTTP 状态 | 说明 |
|--------|-----------|------|
| `TOOL_NOT_FOUND` | 404 | 工具不存在 |
| `INVALID_PARAMS` | 400 | 参数验证失败 |
| `EXECUTION_ERROR` | 500 | 工具执行异常 |
| `INTERNAL_ERROR` | 500 | 系统内部错误 |

### 6.4 执行异常捕获

```python
# app/core/executor.py
class ToolExecutor:
    @staticmethod
    def execute(tool_id: str, params: Dict[str, Any]) -> Dict[str, Any]:
        tool = ToolRegistry.get(tool_id)
        if not tool:
            raise ToolNotFoundError(tool_id)

        try:
            if error := tool.validate(params):
                raise InvalidParamsError(error)
            result = tool.execute(params)
        except Exception as e:
            raise ExecutionError(f"执行失败: {str(e)}")

        return result
```

## 附：SQLite 数据模型

```python
# app/models/tool.py
from sqlalchemy import Column, String, Text, Boolean
from app.database import Base

class ToolModel(Base):
    __tablename__ = "tools"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    category = Column(String, nullable=False)
    input_schema = Column(Text)  # JSON
    output_schema = Column(Text)  # JSON
    is_active = Column(Boolean, default=True)

# 工具执行日志（可选）
class ExecutionLog(Base):
    __tablename__ = "execution_logs"

    id = Column(Integer, primary_key=True)
    tool_id = Column(String, nullable=False)
    params = Column(Text)  # JSON
    result = Column(Text)  # JSON
    execution_time_ms = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
```

## 总结

- **工具注册**：装饰器 `@tool_registry.register` 自动注册，继承 `BaseTool` 实现 `execute()` 方法
- **执行流程**：路由 → 验证 → 执行 → 响应，简单高效
- **扩展方式**：新增工具只需创建 `app/tools/<category>/xxx.py`，自动被发现
- **错误处理**：统一异常类 + 全局处理器，清晰的错误码体系