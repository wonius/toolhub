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
