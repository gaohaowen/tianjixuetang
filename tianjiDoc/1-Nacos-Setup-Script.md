# 1-Nacos 启动脚本 (Nacos Setup Script)

## 快速启动（开发环境）

### 1. 清理旧环境

```bash
# 停止并删除旧容器
docker rm -f nacos

# 删除旧数据卷（可选）
docker volume rm nacos-data
```

### 2. 启动 Nacos

```bash
docker run --name nacos -d \
  --platform linux/amd64 \
  -p 8848:8848 \
  -p 9848:9848 \
  -e MODE=standalone \
  -e JVM_XMS=512m \
  -e JVM_XMX=512m \
  -e NACOS_AUTH_ENABLE=false \
  nacos/nacos-server:v2.2.3
```

### 3. 查看日志

```bash
docker logs -f nacos
```

等待出现 `Nacos started successfully` 即启动完成。

### 4. 访问控制台

- **地址**：http://localhost:8848/nacos
- **账号**：nacos
- **密码**：nacos

---

## 常用命令

```bash
# 查看状态
docker ps | grep nacos

# 停止 Nacos
docker stop nacos

# 启动 Nacos
docker start nacos

# 删除 Nacos
docker rm -f nacos

# 进入容器
docker exec -it nacos bash
```

---

## 参数说明

| 参数 | 说明 |
|------|------|
| `--platform linux/amd64` | Mac M1/M2/M3 需要（ARM64 转译） |
| `-p 8848:8848` | HTTP 端口 |
| `-p 9848:9848` | GRPC 端口 |
| `-e MODE=standalone` | 单机模式 |
| `-e JVM_XMS=512m` | JVM 最小内存 |
| `-e JVM_XMX=512m` | JVM 最大内存 |
| `-e NACOS_AUTH_ENABLE=false` | 关闭认证（开发环境） |

---

## 注意事项

1. **Mac M1/M2/M3** 必须加 `--platform linux/amd64`
2. **端口占用**：确保 8848 和 9848 未被占用
3. **内存设置**：开发环境 512m 足够，生产建议 2g+
