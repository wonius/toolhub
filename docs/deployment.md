# 部署方案设计

## 1. Docker 架构

### 容器设计

```
┌─────────────────────────────────────────────────────────────┐
│                        VPS Host                             │
│                                                          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐   │
│  │   Nginx     │  │   Frontend   │  │     Backend     │   │
│  │  (Gateway)  │──│  (Vue3 SPA)  │  │   (FastAPI)     │   │
│  │   :80/:443  │  │   :5173      │  │     :8000       │   │
│  └──────┬──────┘  └─────────────┘  └────────┬────────┘   │
│         │                                      │            │
│         │         ┌─────────────┐              │            │
│         └─────────│   SQLite    │─────────────┘            │
│                   │  (数据持久化)  │                         │
│                   └─────────────┘                          │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  nginx:
    image: nginx:alpine
    container_name: toolhub-nginx
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./frontend/dist:/usr/share/nginx/html:ro
    depends_on:
      - frontend
      - backend
    restart: unless-stopped
    networks:
      - toolhub-net

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: toolhub-frontend
    expose:
      - "5173"
    volumes:
      - /app/node_modules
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
      - DATABASE_URL=sqlite:///data/toolhub.db
      - LOG_LEVEL=INFO
    restart: unless-stopped
    networks:
      - toolhub-net

networks:
  toolhub-net:
    driver: bridge
```

---

## 2. Nginx 配置

### nginx/nginx.conf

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

        # 前端静态文件
        root /usr/share/nginx/html;
        index index.html;

        # SPA 路由支持
        location / {
            try_files $uri $uri/ /index.html;
        }

        # 静态资源缓存
        location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2)$ {
            expires 1y;
            add_header Cache-Control "public, immutable";
        }

        # API 反向代理
        location /api/ {
            proxy_pass http://backend:8000/;
            proxy_http_version 1.1;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_read_timeout 300;
            proxy_connect_timeout 300;
        }

        # WebSocket 支持（预留）
        location /ws/ {
            proxy_pass http://backend:8000/ws/;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "upgrade";
            proxy_set_header Host $host;
            proxy_read_timeout 86400;
        }
    }
}
```

---

## 3. 环境变量

### backend/.env 示例

```bash
# 数据库
DATABASE_URL=sqlite:///data/toolhub.db

# FastAPI
LOG_LEVEL=INFO
CORS_ORIGINS=http://localhost,https://yourdomain.com

# 安全密钥（生产环境必须修改）
SECRET_KEY=your-secret-key-change-in-production

# 应用
APP_NAME=ToolHub
APP_VERSION=1.0.0
DEBUG=false
```

### 前端环境变量 (frontend/.env)

```bash
VITE_API_BASE_URL=/api
VITE_APP_TITLE=ToolHub
```

---

## 4. 一键部署

### deploy.sh

```bash
#!/bin/bash
set -e

# ============================================================
# ToolHub 一键部署脚本
# 使用方法: ./deploy.sh
# ============================================================

echo "=========================================="
echo "  ToolHub VPS 一键部署"
echo "=========================================="

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# 检查 Docker 和 Docker Compose
check_docker() {
    echo -e "${YELLOW}[1/6] 检查 Docker 环境...${NC}"
    if ! command -v docker &> /dev/null; then
        echo -e "${RED}错误: Docker 未安装${NC}"
        exit 1
    fi
    if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
        echo -e "${RED}错误: Docker Compose 未安装${NC}"
        exit 1
    fi
    echo -e "${GREEN}Docker 环境检查通过${NC}"
}

# 创建必要目录
create_dirs() {
    echo -e "${YELLOW}[2/6] 创建目录结构...${NC}"
    mkdir -p nginx frontend/dist data
    echo -e "${GREEN}目录创建完成${NC}"
}

# 构建前端
build_frontend() {
    echo -e "${YELLOW}[3/6] 构建前端...${NC}"
    if [ ! -f frontend/package.json ]; then
        echo -e "${RED}错误: frontend/package.json 不存在${NC}"
        exit 1
    fi
    cd frontend
    npm install
    npm run build
    cd ..
    echo -e "${GREEN}前端构建完成${NC}"
}

# 构建后端
build_backend() {
    echo -e "${YELLOW}[4/6] 构建后端...${NC}"
    if [ ! -f backend/main.py ]; then
        echo -e "${RED}错误: backend/main.py 不存在${NC}"
        exit 1
    fi
    cd backend
    pip install -r requirements.txt --no-cache-dir
    cd ..
    echo -e "${GREEN}后端构建完成${NC}"
}

# 启动服务
start_services() {
    echo -e "${YELLOW}[5/6] 启动 Docker 容器...${NC}"
    if docker compose version &> /dev/null; then
        docker compose up -d --build
    else
        docker-compose up -d --build
    fi
    echo -e "${GREEN}服务启动完成${NC}"
}

# 验证部署
verify() {
    echo -e "${YELLOW}[6/6] 验证部署状态...${NC}"
    sleep 5
    if curl -s http://localhost/api/health &> /dev/null; then
        echo -e "${GREEN}=========================================="
        echo -e "  部署成功!"
        echo -e "  访问地址: http://your-server-ip"
        echo -e "==========================================${NC}"
    else
        echo -e "${YELLOW}警告: 健康检查未通过，请检查容器日志${NC}"
        docker compose logs
    fi
}

# 主流程
main() {
    check_docker
    create_dirs
    build_frontend
    build_backend
    start_services
    verify
}

main "$@"
```

### 快速部署（预构建场景）

```bash
#!/bin/bash
# 适用于已有构建产物的快速部署
docker compose up -d --build
```

---

## 5. 更新流程

### 5.1 代码更新

```bash
# 拉取最新代码
git pull origin main

# 重新构建并启动
docker compose up -d --build

# 查看日志
docker compose logs -f
```

### 5.2 数据库备份

```bash
#!/bin/bash
# 备份脚本 backup.sh

BACKUP_DIR="./backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
DB_FILE="./data/toolhub.db"

mkdir -p $BACKUP_DIR

# 备份数据库
cp $DB_FILE "$BACKUP_DIR/toolhub_${TIMESTAMP}.db"

# 保留最近 30 天备份
find $BACKUP_DIR -name "toolhub_*.db" -mtime +30 -delete

echo "备份完成: $BACKUP_DIR/toolhub_${TIMESTAMP}.db"
```

### 5.3 数据库迁移

```bash
# 进入后端容器执行迁移
docker exec -it toolhub-backend python -m alembic upgrade head

# 或执行 SQL 脚本
docker exec -it toolhub-backend python -c "from backend.db import init_db; init_db()"
```

### 5.4 回滚方案

```bash
# 停止服务
docker compose down

# 恢复数据库
cp backups/toolhub_YYYYMMDD_HHMMSS.db ./data/toolhub.db

# 使用旧版本镜像/代码重新构建
git checkout <旧版本tag>
docker compose up -d --build
```

---

## 6. 目录结构

```
toolhub/
├── docker-compose.yml      # Docker 编排配置
├── deploy.sh              # 一键部署脚本
├── backup.sh               # 数据库备份脚本
├── nginx/
│   └── nginx.conf          # Nginx 配置
├── backend/
│   ├── Dockerfile          # 后端构建文件
│   ├── requirements.txt    # Python 依赖
│   ├── main.py             # FastAPI 入口
│   └── ...
├── frontend/
│   ├── Dockerfile          # 前端构建文件
│   ├── package.json        # 前端依赖
│   ├── vite.config.ts      # Vite 配置
│   └── dist/               # 构建产物（自动生成）
└── data/
    └── toolhub.db          # SQLite 数据库（自动创建）
```

---

## 7. Dockerfile 参考

### backend/Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### frontend/Dockerfile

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

---

## 8. 健康检查

### 后端健康端点

```python
# backend/main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "toolhub-backend"}
```

### Nginx 健康检查

```nginx
location /health {
    access_log off;
    return 200 "healthy";
    add_header Content-Type text/plain;
}
```
