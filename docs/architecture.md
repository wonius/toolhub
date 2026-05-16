# 系统架构设计

## 1. 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (Vue3)                        │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────────────┐  │
│  │  Tool   │  │  Tool   │  │  Tool   │  │   Settings/    │  │
│  │  Card   │  │  Card   │  │  Card   │  │   Admin UI     │  │
│  └────┬────┘  └────┬────┘  └────┬────┘  └────────┬────────┘  │
│       └───────────┴───────────┴─────────────────┘           │
│                         │ API Request                       │
└─────────────────────────┼─────────────────────────────────┘
                          │ HTTP/REST
┌─────────────────────────┼─────────────────────────────────┐
│                     Backend (FastAPI)                       │
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐  │
│  │  API Router    │  │  Tool Executor │  │ Plugin Loader│  │
│  │  (REST/WS)    │──│  (Sandboxed)   │──│  (Dynamic)   │  │
│  └────────────────┘  └────────────────┘  └──────┬───────┘  │
│       │                                          │          │
│       ▼                                          ▼          │
│  ┌────────────────┐                    ┌────────────────┐   │
│  │  SQLite DB     │                    │  Tool Plugins  │   │
│  │  (Metadata)   │                    │  (Python)      │   │
│  └────────────────┘                    └────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### 架构层次

| 层级 | 组件 | 职责 |
|------|------|------|
| 表现层 | Vue3 + Element Plus | 工具展示、用户交互、结果渲染 |
| 接口层 | FastAPI API Router | 请求路由、参数校验 |
| 执行层 | Tool Executor | 工具调度、沙箱隔离、结果收集 |
| 插件层 | Plugin Loader | 动态加载、配置解析、工具注册 |
| 数据层 | SQLite | 工具元数据、配置、执行日志 |

## 2. 模块设计

### 2.1 前端模块 (frontend/)

```
frontend/
├── src/
│   ├── views/
│   │   ├── Home.vue              # 工具列表/首页
│   │   ├── ToolDetail.vue        # 单个工具执行页面
│   │   └── Admin.vue             # 工具管理后台
│   ├── components/
│   │   ├── tool/                 # 工具相关组件
│   │   │   ├── ToolCard.vue      # 工具卡片
│   │   │   ├── ToolInput.vue     # 动态输入组件
│   │   │   └── ToolOutput.vue    # 结果展示组件
│   │   └── layout/
│   │       ├── Sidebar.vue       # 左侧导航
│   │       └── Header.vue        # 顶部栏
│   ├── stores/
│   │   └── toolStore.ts         # 工具状态管理
│   ├── api/
│   │   └── index.ts             # API 调用封装
│   └── types/
│       └── tool.ts              # 工具类型定义
```

### 2.2 后端模块 (backend/)

```
backend/
├── app/
│   ├── main.py                  # FastAPI 入口
│   ├── api/
│   │   ├── routes/
│   │   │   ├── tools.py         # 工具 CRUD API
│   │   │   ├── execute.py       # 工具执行 API
│   │   │   └── admin.py         # 管理 API
│   │   └── deps.py              # 依赖注入
│   ├── core/
│   │   ├── config.py            # 配置管理
│   │   ├── security.py          # 安全相关
│   │   └── executor.py          # 工具执行器
│   ├── models/
│   │   ├── tool.py              # 工具数据模型
│   │   └── execution.py         # 执行记录模型
│   ├── plugins/
│   │   ├── loader.py            # 插件加载器
│   │   ├── registry.py          # 插件注册表
│   │   └── sandbox.py           # 沙箱隔离
│   └── db/
│       └── database.py          # SQLite 连接
├── plugins/                      # 工具插件目录
│   ├── base/
│   │   ├── __init__.py
│   │   └── base_tool.py
│   ├── text/
│   │   ├── json_formatter.py
│   │   └── regex_tester.py
│   ├── encoder/
│   │   ├── base64_tool.py
│   │   └── url_encoder.py
│   └── developer/
│       ├── hash_generator.py
│       └── jwt_decoder.py
└── config/
    └── tools.json                # 工具配置文件
```

### 2.3 插件接口 (Plugin Interface)

```python
# plugins/base/base_tool.py
from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseTool(ABC):
    """所有工具插件的基类"""

    metadata: Dict[str, Any] = {
        "id": "",
        "name": "",
        "description": "",
        "category": "",
        "input_schema": {},
        "output_schema": {},
        "version": "1.0.0",
    }

    @abstractmethod
    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        执行工具逻辑
        Args:
            params: 经过验证的输入参数
        Returns:
            包含 'success', 'data', 'error' 的字典
        """
        pass

    def validate(self, params: Dict[str, Any]) -> bool:
        """可选的参数验证"""
        return True
```

## 3. API 设计

### 3.1 核心 API 端点

| 方法 | 路径 | 描述 |
|------|------|------|
| GET | `/api/v1/tools` | 获取工具列表 |
| GET | `/api/v1/tools/{tool_id}` | 获取工具详情 |
| POST | `/api/v1/tools/{tool_id}/execute` | 执行工具 |
| GET | `/api/v1/tools/{tool_id}/schema` | 获取工具 schema |
| GET | `/api/v1/categories` | 获取分类列表 |
| GET | `/api/v1/health` | 健康检查 |

### 3.2 响应格式

```json
// 成功响应
{
  "success": true,
  "data": { ... },
  "error": null,
  "timestamp": "2025-01-15T10:30:00Z"
}

// 错误响应
{
  "success": false,
  "data": null,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input parameters",
    "details": { ... }
  },
  "timestamp": "2025-01-15T10:30:00Z"
}
```

### 3.3 工具执行 API

**POST `/api/v1/tools/{tool_id}/execute`**

Request:
```json
{
  "params": {
    "input": "your text here",
    "options": { "indent": 2 }
  }
}
```

Response:
```json
{
  "success": true,
  "data": {
    "output": "formatted result",
    "execution_time_ms": 15
  },
  "error": null
}
```

## 4. 工具插件机制

### 4.1 配置驱动的插件系统

新增工具只需：
1. 在 `plugins/{category}/` 下创建 Python 文件（继承 BaseTool）
2. 在 `config/tools.json` 中添加配置

### 4.2 工具配置文件 (config/tools.json)

```json
{
  "tools": [
    {
      "id": "json_formatter",
      "name": "JSON 格式化",
      "description": "格式化 JSON 字符串",
      "category": "text",
      "version": "1.0.0",
      "enabled": true,
      "plugin_file": "text/json_formatter.py",
      "input_schema": {
        "properties": {
          "input": {
            "type": "string",
            "component": "textarea"
          }
        }
      }
    }
  ],
  "categories": [
    { "id": "text", "name": "文本处理" },
    { "id": "encoder", "name": "编码转换" },
    { "id": "developer", "name": "开发工具" }
  ]
}
```

### 4.3 插件隔离 (Sandbox)

```python
# plugins/sandbox.py
import signal

class Sandbox:
    def __init__(self, timeout_seconds: int = 30):
        self.timeout = timeout_seconds

    def execute(self, tool_instance, params: dict) -> dict:
        def timeout_handler(signum, frame):
            raise TimeoutError(f"Execution exceeded {self.timeout}s")

        old_handler = signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(self.timeout)

        try:
            result = tool_instance.execute(params)
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, old_handler)

        return result
```

## 5. 数据流

### 5.1 工具执行数据流

```
User Input
    │
    ▼
┌─────────────────┐
│  Frontend Form   │  1. 根据 input_schema 动态渲染输入表单
│  (Vue + Element) │  2. 用户填写参数
└────────┬────────┘
         │ POST /api/v1/tools/{id}/execute
         ▼
┌─────────────────┐
│  API Router     │  3. 参数校验 (Pydantic)
│  (FastAPI)      │  4. 路由到执行器
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Tool Executor  │  5. 从 PluginRegistry 获取工具实例
│                 │  6. 调用 sandbox.execute()
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Plugin Execute │  7. 执行业务逻辑
│  (Python Code)   │  8. 返回结果字典
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Response Formatter │  9. 包装成标准响应格式
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Frontend Output │  10. 根据 output_schema 渲染结果
└─────────────────┘
```

### 5.2 工具注册数据流

```
config/tools.json → Plugin Loader → Plugin Registry → SQLite (缓存)
```

## 6. 技术栈

### 6.1 前端依赖

| 包 | 版本 | 用途 |
|---|------|------|
| vue | ^3.4.0 | 核心框架 |
| vue-router | ^4.2.0 | 路由 |
| pinia | ^2.1.0 | 状态管理 |
| element-plus | ^2.5.0 | UI 组件库 |
| axios | ^1.6.0 | HTTP 客户端 |

### 6.2 后端依赖

| 包 | 版本 | 用途 |
|---|------|------|
| fastapi | 0.109.0 | Web 框架 |
| uvicorn | 0.27.0 | ASGI 服务器 |
| pydantic | 2.5.0 | 数据验证 |
| sqlalchemy | 2.0.25 | ORM |
| aiosqlite | 0.19.0 | 异步 SQLite |

## 7. 设计决策记录 (ADR)

### ADR-001: 使用 SQLite 作为数据库

**决策**: SQLite + SQLAlchemy (异步 aiosqlite)

**正面**: 零配置、文件即数据库、适合单机部署

**负面**: 不适合多进程写入、并发能力有限

---

### ADR-002: 配置驱动的插件机制

**决策**: tools.json 配置文件 + 动态 import

**正面**: 工具运营者可通过修改 JSON 添加工具

**负面**: 需要遵循固定的文件路径约定

---

### ADR-003: 插件隔离方案

**决策**: 进程级隔离 + 超时控制

**正面**: 实现简单，有效防止大多数攻击

**负面**: 有一定性能开销
