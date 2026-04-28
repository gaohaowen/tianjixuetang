# 2-Redis 启动脚本 (Redis Setup Script)

## 快速启动（单节点）

### 1. 清理旧环境

```bash
# 停止并删除旧容器
docker rm -f redis

# 删除旧数据卷（可选）
docker volume rm redis-data
```

### 2. 启动 Redis

```bash
docker run --name redis -d \
  -p 6379:6379 \
  --memory=256m \
  -v redis-data:/data \
  redis:7.0 \
  redis-server --appendonly yes
```

### 3. 验证启动

```bash
# 查看容器状态
docker ps | grep redis

# 连接测试
docker exec -it redis redis-cli ping

# 返回 PONG 即成功
```

---

## 常用命令

```bash
# 查看日志
docker logs -f redis

# 停止 Redis
docker stop redis

# 启动 Redis
docker start redis

# 删除 Redis
docker rm -f redis

# 进入 Redis 客户端
docker exec -it redis redis-cli

# 查看内存使用
docker exec -it redis redis-cli info memory
```

---

## 参数说明

| 参数 | 说明 |
|------|------|
| `--name redis` | 容器名称 |
| `-p 6379:6379` | 映射端口 |
| `--memory=256m` | 限制内存 256MB |
| `-v redis-data:/data` | 数据持久化 |
| `--appendonly yes` | 开启 AOF 持久化 |

---

## 注意事项

1. **Mac M1/M2/M3** 会自动拉取 ARM64 镜像
2. **内存限制**：开发环境 256MB 足够
3. **数据持久化**：重启后数据不丢失
