# ToolHub - 在线开发者工具箱

⚡ 简洁高效的在线工具箱，提供 Base64、JSON、XML、SQL、哈希、文本对比等常用开发工具。

[English](./README_EN.md) | 中文

## 功能特性

- **17+ 开发工具**：编码转换、格式化、文本处理、开发工具、转换器、生成器
- **4 种主题**：深色（VSCode）、浅色、海洋蓝、森林绿
- **字符级 Diff**：文本对比工具支持逐字符高亮显示差异
- **即开即用**：无需安装，浏览器直接访问
- **插件式架构**：通过装饰器轻松添加新工具

## 界面预览

```
┌──────────────────────────────────────────────────────────┐
│  ⚡ ToolHub   全部  编码转换  格式化  文本处理  ...  主题 │
├────────────┬─────────────────────────────────────────────┤
│ 🔍 搜索    │                                             │
│            │  ┌──────────────────────────────────────┐   │
│ 工具列表   │  │ 操作类型: [编码 ▼] [解码 ▼]           │   │
│            │  │              [交换] [清空] [执行]    │   │
│ ▸ 编码转换 │  └──────────────────────────────────────┘   │
│   Base64   │                                             │
│   URL编码  │  ┌──────────────────────────────────────┐   │
│   哈希     │  │                                      │   │
│ ▸ 格式化   │  │           输入内容                     │   │
│   JSON    │  │                                      │   │
│   XML     │  │                                      │   │
│   SQL     │  └──────────────────────────────────────┘   │
│            │                                             │
│            │  ┌──────────────────────────────────────┐   │
│            │  │           输出结果                  │   │
│            │  └──────────────────────────────────────┘   │
└────────────┴─────────────────────────────────────────────┘
```

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Vue 3 + TypeScript + Vite + Pinia + Element Plus |
| 后端 | Python 3.11 + FastAPI + SQLAlchemy (异步) |
| 数据库 | SQLite (通过 aiosqlite 实现异步) |
| 部署 | Nginx + Systemd |

## 快速开始

### 前置要求

- Node.js 18+
- Python 3.11+
- npm 或 pnpm

### 1. 克隆项目

```bash
git clone https://github.com/username/toolhub.git
cd toolhub
```

### 2. 启动后端

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 3. 启动前端

```bash
cd frontend
npm install
npm run dev
```

### 4. 访问

打开浏览器访问 http://localhost:5173

## 工具列表

| 分类 | 工具 |
|------|------|
| 编码转换 | Base64、URL 编码、哈希计算 |
| 格式化 | JSON、XML、SQL、HTML |
| 文本处理 | Prompt 压缩/解压缩、文本对比 |
| 开发工具 | JWT 解码、URL 解析、Cron 表达式 |
| 转换器 | 时间戳、颜色、进制、UUID |
| 生成器 | 二维码、验证码、密码生成 |

## 项目结构

```
toolhub/
├── backend/               # FastAPI 后端
│   ├── app/
│   │   ├── api/           # API 路由
│   │   ├── core/          # 核心模块 (BaseTool, Registry)
│   │   └── tools/         # 工具实现
│   ├── requirements.txt
│   └── main.py
├── frontend/              # Vue3 前端
│   ├── src/
│   │   ├── components/    # Vue 组件
│   │   ├── stores/        # Pinia 状态管理
│   │   └── api/           # API 客户端
│   ├── package.json
│   └── vite.config.ts
├── docs/                  # 文档
├── README.md
└── SPEC.md               # 技术规格说明
```

## API 文档

启动后端后访问 http://localhost:8000/docs 查看 Swagger 文档。

| 方法 | 路径 | 描述 |
|------|------|------|
| GET | `/api/v1/tools` | 获取工具列表 |
| GET | `/api/v1/tools/{id}` | 获取工具详情 |
| POST | `/api/v1/tools/{id}/execute` | 执行工具 |
| GET | `/api/v1/categories` | 获取分类列表 |
| GET | `/api/v1/health` | 健康检查 |

## 部署

详细部署文档请参考 [DEPLOY.md](./DEPLOY.md)

快速部署：

```bash
# 使用一键脚本（需要 root 权限）
sudo bash deploy.sh
```

## 开发

### 添加新工具

1. 在 `backend/app/tools/` 下创建新的 Python 文件
2. 继承 `BaseTool` 类并实现 `execute` 方法
3. 使用 `@tool_registry.register` 装饰器注册

```python
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry

@tool_registry.register
class MyTool(BaseTool):
    metadata = ToolMetadata(
        id="my-tool",
        name="我的工具",
        description="工具描述",
        category="converter",
        input_schema={...},
        output_schema={...}
    )

    def execute(self, params):
        return {"result": "..."}
```

### 前端组件

工具通过 `input_schema` 动态渲染表单，无需手动创建组件。

## License

MIT