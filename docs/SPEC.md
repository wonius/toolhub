# ToolHub 技术规格说明书

## 1. 项目概述

ToolHub 是一个在线工具箱平台，提供 17 种常用开发工具（编码转换、格式化、文本处理、开发工具、转换器、生 成器），采用 Vue3 + FastAPI + SQLite 的前后端分离架构，支持插件式扩展。

---

## 2. 技术架构

前后端分离架构，Nginx 作为网关统一入口。

```
┌─────────────────────────────────────────────────────────────┐
│                      VPS Host                               │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐    │
│  │   Nginx     │  │   Frontend   │  │     Backend     │    │
│  │  (Gateway)  │──│  (Vue3 SPA)  │  │   (FastAPI)     │    │
│  │   :80/:443  │  │   :5173      │  │     :8000       │    │
│  └──────┬──────┘  └─────────────┘  └────────┬────────┘    │
│         │                                      │             │
│         │         ┌─────────────┐              │             │
│         └─────────│   SQLite    │─────────────┘             │
│                   │  (数据持久化)  │                          │
│                   └─────────────┘                           │
└─────────────────────────────────────────────────────────────┘
```

| 层级 | 组件 | 职责 |
|------|------|------|
| 网关层 | Nginx | 静态资源服务、API 反向代理、SPA 路由 |
| 表现层 | Vue3 + Element Plus | 工具展示、用户交互、结果渲染 |
| 接口层 | FastAPI API Router | 请求路由、参数校验 |
| 执行层 | Tool Executor | 工具调度、超时控制、结果收集 |
| 插件层 | Tool Registry | 动态加载、配置解析、工具注册 |
| 数据层 | SQLite | 工具元数据、配置、执行日志 |

---

## 3. 前端设计

### 3.1 UI 布局

```
+--------------------------------------------------+
|  [Logo] [Category Dropdown]            [Settings] |  <- Header (48px)
+--------------------------------------------------+
|        |                                          |
| Tool   |         Tool Interface                   |
| List   |  +----------------------------------+   |
|        |  |  Input Panel                     |   |
| [Search]  |  +----------------------------------+   |
|        |  |                                  |   |
| [Base] |  |  Output Panel                   |   |
| [URL ] |  |                                  |   |
| [JSON] |  +----------------------------------+   |
| [Hash] |                                          |
| [... ] |  [Copy] [Clear] [Swap]      [Process]   |  <- Action Bar
+--------+------------------------------------------+
```

| 区域 | 职责 | 尺寸 |
|------|------|------|
| Header | Logo、分类下拉、设置 | 48px 固定高度 |
| Sidebar | 工具列表、搜索 | 240px 固定宽度，可折叠 |
| Main | 输入区 + 输出区 + 操作栏 | 自适应剩余空间 |
| Action Bar | 通用操作按钮 | 48px 固定高度 |

### 3.2 组件架构

```
App
├── AppHeader
│   ├── Logo
│   ├── CategoryDropdown
│   └── SettingsButton
│
├── ToolLayout
│   ├── ToolSidebar
│   │   ├── SearchInput
│   │   └── ToolList → ToolItem
│   │
│   └── ToolMain
│       ├── ToolPanel
│       │   ├── InputSection → InputRenderer
│       │   └── OutputSection → OutputRenderer
│       └── ActionBar (Copy/Clear/Swap/Process)
│
└── ToolRenderer (dynamic)
    ├── TextInput / TextArea
    ├── FileUpload
    ├── SelectDropdown
    ├── KeyValueEditor
    └── CodeEditor (Monaco)
```

### 3.3 工具渲染机制

配置驱动架构，每个工具通过配置对象定义，由 `ToolRenderer` 动态渲染表单。

```typescript
interface ToolConfig {
  id: string;           // 工具 ID，如 "base64"
  name: string;          // 显示名称
  description: string;   // 功能描述
  category: string;      // 分类 ID
  icon?: string;         // emoji 图标

  input: InputConfig;    // 输入配置
  output: OutputConfig;  // 输出配置
  processor: string;     // processor ID，与后端 tool_id 对应
  autoProcess?: boolean;  // 输入变化时自动处理
}
```

---

## 4. 后端设计

### 4.1 项目结构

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
│   │   ├── tools.py            # 工具列表/详情 API
│   │   ├── execute.py          # 工具执行 API
│   │   └── categories.py        # 分类 API
│   │
│   ├── core/                   # 核心模块
│   │   ├── __init__.py
│   │   ├── base.py             # BaseTool 基类
│   │   ├── registry.py         # 工具注册表
│   │   ├── executor.py         # 工具执行器
│   │   └── exceptions.py       # 异常定义
│   │
│   ├── tools/                  # 工具实现
│   │   ├── __init__.py
│   │   ├── encoder/            # 编码转换
│   │   │   ├── base64.py
│   │   │   ├── url_encode.py
│   │   │   └── hash.py
│   │   ├── formatter/          # 格式化
│   │   │   ├── json_formatter.py
│   │   │   ├── xml_formatter.py
│   │   │   ├── sql_formatter.py
│   │   │   └── html_formatter.py
│   │   ├── text/               # 文本处理
│   │   │   ├── regex_tester.py
│   │   │   ├── diff.py
│   │   │   └── csv_json.py
│   │   ├── developer/          # 开发工具
│   │   │   ├── jwt_decoder.py
│   │   │   ├── cron_parser.py
│   │   │   ├── url_parser.py
│   │   │   └── port_scanner.py
│   │   ├── converter/          # 转换器
│   │   │   ├── timestamp.py
│   │   │   ├── color.py
│   │   │   ├── radix.py
│   │   │   └── uuid.py
│   │   └── generator/          # 生成器
│   │       ├── qrcode.py
│   │       ├── captcha.py
│   │       └── password.py
│   │
│   ├── models/                 # SQLAlchemy 模型
│   │   ├── __init__.py
│   │   ├── tool.py
│   │   └── execution.py
│   │
│   └── schemas/                # Pydantic 模型
│       ├── __init__.py
│       ├── request.py
│       └── response.py
│
├── tests/
├── docs/
├── pyproject.toml
└── requirements.txt
```

### 4.2 插件机制

**基类定义：**

```python
# app/core/base.py
@dataclass
class ToolMetadata:
    id: str                           # 唯一标识，如 "base64"
    name: str                         # 显示名称
    description: str                  # 功能描述
    category: str                      # 分类 ID
    input_schema: Dict[str, Any]       # 输入参数 JSON Schema
    output_schema: Dict[str, Any]      # 输出结果 Schema
    sync_execution: bool = True

class BaseTool(ABC):
    metadata: ToolMetadata

    @abstractmethod
    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        pass

    def validate(self, params: Dict[str, Any]) -> Optional[str]:
        return None
```

**注册方式（装饰器）：**

```python
# app/tools/encoder/base64.py
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class Base64Tool(BaseTool):
    metadata = ToolMetadata(
        id="base64",
        name="Base64 编码/解码",
        description="对字符串进行 Base64 编码或解码",
        category="encoder",
        input_schema={...},
        output_schema={...}
    )

    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        # 实现逻辑
        return {"result": "..."}
```

**自动初始化（app/tools/__init__.py）：**

```python
from app.tools.encoder import *
from app.tools.formatter import *
from app.tools.text import *
from app.tools.developer import *
from app.tools.converter import *
from app.tools.generator import *
```

### 4.3 API 设计

| 方法 | 路径 | 描述 |
|------|------|------|
| GET | `/api/v1/tools` | 获取工具列表 |
| GET | `/api/v1/tools/{tool_id}` | 获取工具详情 |
| POST | `/api/v1/tools/{tool_id}/execute` | 执行工具 |
| GET | `/api/v1/tools/{tool_id}/schema` | 获取工具 schema |
| GET | `/api/v1/categories` | 获取分类列表 |
| GET | `/api/v1/health` | 健康检查 |

**响应格式：**

```json
{
  "success": true,
  "data": { ... },
  "error": null,
  "timestamp": "2025-01-15T10:30:00Z"
}
```

**工具执行 API：**

```
POST /api/v1/tools/{tool_id}/execute

Request:  { "params": { "input": "...", "options": {} } }
Response: { "success": true, "data": { "output": "...", "execution_time_ms": 15 } }
```

### 4.4 错误处理

| 错误码 | HTTP 状态 | 说明 |
|--------|-----------|------|
| `TOOL_NOT_FOUND` | 404 | 工具不存在 |
| `INVALID_PARAMS` | 400 | 参数验证失败 |
| `EXECUTION_ERROR` | 500 | 工具执行异常 |

---

## 5. 工具清单

共 21 个工具，分为 6 个分类。

| 分类 | 工具 ID | 名称 | Processor ID | 说明 |
|------|---------|------|-------------|------|
| **encoder** | `base64` | Base64 编码/解码 | `base64` | 对字符串进行 Base64 编码或解码 |
| **encoder** | `url-encode` | URL 编码/解码 | `url-encode` | 对 URL 特殊字符进行编码或解码 |
| **encoder** | `hash` | 哈希计算 | `hash` | 计算 MD5、SHA1、SHA256、SHA512 哈希值 |
| **formatter** | `json` | JSON 格式化 | `json` | 格式化或压缩 JSON 字符串 |
| **formatter** | `xml` | XML 格式化 | `xml` | 格式化或压缩 XML 字符串 |
| **formatter** | `sql` | SQL 格式化 | `sql` | 格式化 SQL 查询语句 |
| **formatter** | `html` | HTML 格式化 | `html` | 格式化或压缩 HTML 代码 |
| **text** | `regex` | 正则表达式测试 | `regex` | 测试正则表达式，查看匹配结果 |
| **text** | `diff` | 文本对比 | `diff` | 对比两段文本的差异 |
| **text** | `csv-json` | CSV 转 JSON | `csv-json` | 将 CSV 格式转换为 JSON 数组 |
| **developer** | `jwt` | JWT 解码 | `jwt` | 解析 JWT Token，查看 Header 和 Payload |
| **developer** | `cron` | Cron 表达式 | `cron` | 生成或解析 Cron 表达式 |
| **developer** | `url-parse` | URL 解析 | `url-parse` | 解析 URL 各组成部分 |
| **developer** | `port-scan` | 端口扫描 | `port-scan` | 扫描指定主机的端口开放情况 |
| **converter** | `timestamp` | 时间戳转换 | `timestamp` | 在 Unix 时间戳和可读时间之间转换 |
| **converter** | `color` | 颜色转换 | `color` | 在 RGB、HEX、HSL、HSV 之间转换 |
| **converter** | `radix` | 进制转换 | `radix` | 在 2/8/10/16 进制之间转换 |
| **converter** | `uuid` | UUID 生成 | `uuid` | 生成 UUID v4 |
| **generator** | `qrcode` | 二维码 | `qrcode` | 生成或解析二维码 |
| **generator** | `captcha` | 验证码生成 | `captcha` | 生成图形验证码图片 |
| **generator** | `password` | 密码生成 | `password` | 生成随机安全密码 |

---

## 6. 部署方案

### 6.1 目录结构

```
toolhub/
├── docker-compose.yml      # Docker 编排配置
├── deploy.sh               # 一键部署脚本
├── backup.sh               # 数据库备份脚本
├── nginx/
│   └── nginx.conf         # Nginx 配置
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py
│   └── app/               # 应用代码
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   └── dist/              # 构建产物
└── data/
    └── toolhub.db         # SQLite 数据库
```

### 6.2 核心配置

**docker-compose.yml：** Nginx + Frontend (静态) + Backend (FastAPI) + SQLite

**Nginx：** 静态资源服务 + API 反向代理到 `:8000` + SPA 路由 fallback

**环境变量：**
- `DATABASE_URL=sqlite:///data/toolhub.db`
- `LOG_LEVEL=INFO`
- `CORS_ORIGINS=http://localhost,https://yourdomain.com`
- `VITE_API_BASE_URL=/api`

### 6.3 一键部署

```bash
./deploy.sh
```

流程：检查 Docker → 创建目录 → 构建前端 → 构建后端 → 启动容器 → 健康检查

### 6.4 更新与回滚

```bash
# 更新
git pull origin main
docker compose up -d --build

# 回滚
docker compose down
cp backups/toolhub_YYYYMMDD_HHMMSS.db ./data/toolhub.db
git checkout <旧版本tag>
docker compose up -d --build
```

---

## 7. 统一分类映射

### 7.1 分类定义

| 分类 ID | 中文名称 | 说明 |
|--------|---------|------|
| `encoder` | 编码转换 | Base64、URL编码、Hash |
| `formatter` | 格式化 | JSON、XML、SQL、HTML |
| `text` | 文本处理 | 正则、Diff、CSV |
| `developer` | 开发工具 | JWT、Cron、URL解析、端口扫描 |
| `converter` | 转换器 | 时间戳、颜色、进制、UUID |
| `generator` | 生成器 | 二维码、验证码、密码 |

### 7.2 前端分类 → 后端分类 → 工具 ID 映射

| 前端分类 | 后端分类 | 工具 ID | processor ID |
|---------|---------|---------|-------------|
| **编码转换 (encoder)** |
| | `encoder` | `base64` | `base64` |
| | `encoder` | `url-encode` | `url-encode` |
| | `encoder` | `hash` | `hash` |
| **格式化 (formatter)** |
| | `formatter` | `json` | `json` |
| | `formatter` | `xml` | `xml` |
| | `formatter` | `sql` | `sql` |
| | `formatter` | `html` | `html` |
| **文本处理 (text)** |
| | `text` | `regex` | `regex` |
| | `text` | `diff` | `diff` |
| | `text` | `csv-json` | `csv-json` |
| **开发工具 (developer)** |
| | `developer` | `jwt` | `jwt` |
| | `developer` | `cron` | `cron` |
| | `developer` | `url-parse` | `url-parse` |
| | `developer` | `port-scan` | `port-scan` |
| **转换器 (converter)** |
| | `converter` | `timestamp` | `timestamp` |
| | `converter` | `color` | `color` |
| | `converter` | `radix` | `radix` |
| | `converter` | `uuid` | `uuid` |
| **生成器 (generator)** |
| | `generator` | `qrcode` | `qrcode` |
| | `generator` | `captcha` | `captcha` |
| | `generator` | `password` | `password` |

### 7.3 重要设计决策

| 决策项 | 选择 | 理由 |
|--------|------|------|
| 数据库 | SQLite + SQLAlchemy (异步 aiosqlite) | 零配置、文件即数据库、适合单机部署 |
| 插件机制 | 配置驱动 + 装饰器注册 | 工具运营者可通过修改 JSON 或创建 Python 文件添加工具 |
| 插件隔离 | 进程级隔离 + 超时控制 | 实现简单，有效防止大多数攻击 |
| 工具 ID 格式 | kebab-case（如 `url-encode`） | 统一、可读、适合 URL 和文件命名 |
| Processor ID | 与 tool_id 一致（如 `base64`） | 简化前端配置，后端直接查找 |
| API 响应格式 | 统一 envelope（success/data/error/timestamp） | 便于前端统一处理 |

---

## 8. 工具元数据规范

```json
{
  "id": "base64",
  "name": "Base64 编码/解码",
  "nameEn": "Base64 Encode/Decode",
  "description": "对字符串进行 Base64 编码或解码",
  "icon": "🔤",
  "category": "encoder",
  "version": "1.0.0",
  "author": "",
  "tags": ["编码", "转换", "Base64"],
  "input_schema": {
    "type": "object",
    "properties": {
      "action": { "type": "string", "enum": ["encode", "decode"] },
      "content": { "type": "string" }
    }
  },
  "output_schema": {
    "type": "object",
    "properties": {
      "result": { "type": "string" }
    }
  },
  "settings": {
    "cacheable": false,
    "sync_execution": true
  }
}
```

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | string | 是 | 工具唯一标识，kebab-case |
| name | string | 是 | 工具中文名称 |
| nameEn | string | 否 | 工具英文名称 |
| description | string | 是 | 工具功能描述 |
| icon | string | 是 | 工具图标（emoji） |
| category | string | 是 | 分类 ID（见分类定义） |
| version | string | 是 | 工具版本号 |
| author | string | 否 | 工具作者 |
| tags | string[] | 否 | 标签，用于搜索 |
| input_schema | object | 是 | 输入参数 JSON Schema |
| output_schema | object | 是 | 输出结果 Schema |
| settings | object | 是 | 工具配置 |