# ToolHub 部署指南

本文档详细介绍如何在 VPS 上部署 ToolHub。

## 环境要求

- Ubuntu 20.04+ / Debian 11+ / CentOS 8+
- 1GB+ RAM
- 10GB+ 磁盘空间
- Nginx
- Python 3.11+
- Node.js 18+ (仅用于构建前端)
- Git

## 部署方式

推荐使用 **手动部署**（不使用 Docker），更适合个人 VPS。

---

## 一、环境准备

### 1.1 更新系统

```bash
sudo apt update && sudo apt upgrade -y
```

### 1.2 安装 Python 3.11

```bash
# Ubuntu/Debian
sudo apt install -y python3.11 python3.11-venv python3-pip

# CentOS
sudo dnf install -y python311 python311-pip
```

### 1.3 安装 Node.js 18

```bash
# 使用 NodeSource 安装
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# 验证安装
node -v  # 应该显示 v18.x.x
npm -v
```

### 1.4 安装 Nginx

```bash
# Ubuntu/Debian
sudo apt install -y nginx

# CentOS
sudo dnf install -y nginx
```

---

## 二、项目部署

### 2.1 创建目录

```bash
sudo mkdir -p /var/www/toolhub
cd /var/www/toolhub
```

### 2.2 克隆代码

如果你还没有上传代码，先在本地初始化 Git 并推送到 GitHub：

```bash
cd /path/to/ToolHub
git init
git remote add origin https://github.com/你的用户名/toolhub.git
git add .
git commit -m "Initial commit"
git branch -M main
git push -u origin main
```

然后在 VPS 上克隆：

```bash
sudo git clone https://github.com/你的用户名/toolhub.git .
```

### 2.3 构建前端

```bash
cd /var/www/toolhub/frontend

# 安装依赖
npm install

# 构建生产版本
npm run build
```

构建完成后，`dist` 目录包含静态文件。

### 2.4 安装后端依赖

```bash
cd /var/www/toolhub/backend

# 创建虚拟环境（推荐）
python3.11 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

---

## 三、配置 Nginx

### 3.1 创建 Nginx 配置文件

```bash
sudo nano /etc/nginx/sites-available/toolhub
```

写入以下内容：

```nginx
server {
    listen 80;
    server_name your_domain_or_ip;  # 替换为你的域名或 IP

    # 前端静态文件
    root /var/www/toolhub/frontend/dist;
    index index.html;

    # 前端路由
    location / {
        try_files $uri $uri/ /index.html;
    }

    # API 反向代理到后端
    location /api/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }

    # 静态资源缓存
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2)$ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    # 安全头
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
}
```

### 3.2 启用站点

```bash
# 创建软链接
sudo ln -s /etc/nginx/sites-available/toolhub /etc/nginx/sites-enabled/

# 测试配置
sudo nginx -t

# 重载 Nginx
sudo systemctl reload nginx
```

### 3.3 配置 HTTPS (可选但推荐)

使用 Let's Encrypt 免费证书：

```bash
# 安装 certbot
sudo apt install -y certbot python3-certbot-nginx

# 获取证书（需要域名）
sudo certbot --nginx -d your_domain.com

# 自动续期
sudo certbot renew --dry-run
```

---

## 四、配置后端服务

### 4.1 创建 Systemd 服务

```bash
sudo nano /etc/systemd/system/toolhub.service
```

写入以下内容：

```ini
[Unit]
Description=ToolHub FastAPI Backend
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/toolhub/backend
Environment="PATH=/var/www/toolhub/backend/venv/bin"
ExecStart=/var/www/toolhub/backend/venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 2
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
```

### 4.2 启动服务

```bash
# 重载 systemd
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start toolhub

# 设置开机自启
sudo systemctl enable toolhub

# 检查状态
sudo systemctl status toolhub
```

---

## 五、验证部署

### 5.1 检查服务状态

```bash
# 检查 Nginx
sudo systemctl status nginx

# 检查后端
sudo systemctl status toolhub

# 检查端口
sudo ss -tlnp | grep -E '80|8000'
```

### 5.2 测试 API

```bash
# 测试工具列表 API
curl http://localhost/api/v1/tools

# 测试健康检查
curl http://localhost/api/v1/health
```

### 5.3 访问页面

在浏览器中访问 `http://你的服务器IP`，应该能看到 ToolHub 界面。

---

## 六、常用操作

### 6.1 查看日志

```bash
# 后端日志
sudo journalctl -u toolhub -f

# Nginx 访问日志
sudo tail -f /var/log/nginx/access.log

# Nginx 错误日志
sudo tail -f /var/log/nginx/error.log
```

### 6.2 重启服务

```bash
# 重启后端
sudo systemctl restart toolhub

# 重载 Nginx
sudo systemctl reload nginx
```

### 6.3 更新代码

```bash
cd /var/www/toolhub

# 拉取最新代码
sudo git pull

# 重新构建前端
cd frontend && npm install && npm run build

# 重启后端
sudo systemctl restart toolhub
```

### 6.4 数据库位置

SQLite 数据库位于：
```
/var/www/toolhub/backend/data/toolhub.db
```

如需备份：
```bash
sudo cp /var/www/toolhub/backend/data/toolhub.db /path/to/backup/
```

---

## 七、故障排查

### 7.1 后端无法启动

检查 Python 虚拟环境和依赖：
```bash
cd /var/www/toolhub/backend
source venv/bin/activate
pip list  # 查看已安装的包
python -c "import app"  # 测试导入
```

### 7.2 前端无法访问 API

检查 Nginx 配置中的反向代理是否正确：
```bash
# 测试后端是否正常运行
curl http://127.0.0.1:8000/api/v1/health

# 检查 Nginx 错误日志
sudo tail -f /var/log/nginx/error.log
```

### 7.3 权限问题

确保文件权限正确：
```bash
sudo chown -R www-data:www-data /var/www/toolhub
```

---

## 八、目录结构

部署完成后的目录结构：

```
/var/www/toolhub/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   └── tools/
│   ├── data/              # SQLite 数据库
│   ├── venv/              # Python 虚拟环境
│   ├── requirements.txt
│   └── main.py
├── frontend/
│   └── dist/              # 构建后的静态文件
├── docs/
└── README.md
```

---

## 九、安全建议

1. **配置防火墙**
   ```bash
   sudo ufw allow 22   # SSH
   sudo ufw allow 80   # HTTP
   sudo ufw allow 443  # HTTPS
   sudo ufw enable
   ```

2. **禁用 root 登录**（编辑 `/etc/ssh/sshd_config`）
   ```
   PermitRootLogin no
   ```

3. **定期更新系统**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

---

## 十、快捷命令汇总

```bash
# 启动服务
sudo systemctl start toolhub
sudo systemctl start nginx

# 停止服务
sudo systemctl stop toolhub
sudo systemctl stop nginx

# 重启服务
sudo systemctl restart toolhub
sudo systemctl reload nginx

# 查看状态
sudo systemctl status toolhub
sudo systemctl status nginx

# 查看日志
sudo journalctl -u toolhub -f
sudo tail -f /var/log/nginx/access.log

# 更新代码
cd /var/www/toolhub && sudo git pull && cd frontend && sudo npm run build && sudo systemctl restart toolhub
```