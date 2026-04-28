# 3-MySQL 启动脚本 (MySQL Setup Script)

## 快速启动（开发环境）

### 1. 清理旧环境

```bash
# 停止并删除旧容器
docker rm -f mysql

# 删除旧数据卷（可选，会丢失数据）
docker volume rm mysql-data
```

### 2. 启动 MySQL

```bash
docker run --name mysql -d \
  -p 3306:3306 \
  --memory=512m \
  -v mysql-data:/var/lib/mysql \
  -e MYSQL_ROOT_PASSWORD=root123 \
  -e MYSQL_DATABASE=tj_user \
  mysql:8.0 \
  --character-set-server=utf8mb4 \
  --collation-server=utf8mb4_unicode_ci
```

### 3. 验证启动

```bash
# 查看容器状态
docker ps | grep mysql

# 等待 30 秒初始化完成
sleep 30

# 连接测试
docker exec -it mysql mysql -uroot -proot123 -e "SHOW DATABASES;"

# 看到 tj_user 数据库即成功
```

---

## 常用命令

```bash
# 查看日志
docker logs -f mysql

# 停止 MySQL
docker stop mysql

# 启动 MySQL
docker start mysql

# 删除 MySQL
docker rm -f mysql

# 进入 MySQL 客户端
docker exec -it mysql mysql -uroot -proot123

# 查看所有数据库
docker exec -it mysql mysql -uroot -proot123 -e "SHOW DATABASES;"
```

---

## 参数说明

| 参数 | 说明 |
|------|------|
| `--name mysql` | 容器名称 |
| `-p 3306:3306` | 映射端口 |
| `--memory=512m` | 限制内存 512MB |
| `-v mysql-data:/var/lib/mysql` | 数据持久化 |
| `MYSQL_ROOT_PASSWORD=root123` | root 密码 |
| `MYSQL_DATABASE=tj_user` | 默认创建数据库 |
| `utf8mb4` | 支持中文和 emoji |

---

## 创建其他数据库

```bash
# 进入 MySQL
docker exec -it mysql mysql -uroot -proot123

# 创建其他服务的数据库
CREATE DATABASE tj_course CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE DATABASE tj_order CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE DATABASE tj_auth CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# 查看
SHOW DATABASES;

# 退出
EXIT;
```

---

## 连接信息

| 配置项 | 值 |
|--------|-----|
| 主机 | 127.0.0.1 |
| 端口 | 3306 |
| 用户名 | root |
| 密码 | root123 |
| 数据库 | tj_user |

---

## 注意事项

1. **Mac M1/M2/M3** 会自动拉取 ARM64 镜像
2. **首次启动较慢**，需要 30 秒初始化
3. **数据持久化**，重启后数据不丢失
4. **内存限制**：开发环境 512MB 足够
