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
