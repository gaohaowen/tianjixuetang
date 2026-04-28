# YAML 配置文件区别与加载顺序

## 配置文件类型

### 1. application.yml

**作用**：应用主配置

**加载时机**：Spring Boot 启动时加载

**用途**：
- 配置 `spring.application.name`（应用名称）
- 配置端口、日志级别
- 配置数据库连接
- 配置 Redis、RabbitMQ 等中间件

**示例**：
```yaml
spring:
  application:
    name: user-service
  
server:
  port: 8081

logging:
  level:
    root: info
```

### 2. bootstrap.yml

**作用**：引导配置，最先加载

**加载时机**：比 application.yml 更早

**用途**：
- 配置 Nacos 地址（为了从 Nacos 拉取配置）
- 配置配置中心相关
- 配置加密密钥

**示例**：
```yaml
spring:
  cloud:
    nacos:
      server-addr: 127.0.0.1:8848
      config:
        file-extension: yaml
        shared-configs:
          - data-id: shared-redis.yaml
```

### 3. 区别对比

| 特性 | application.yml | bootstrap.yml |
|------|----------------|---------------|
| **加载顺序** | 后 | 先 |
| **用途** | 应用配置 | 引导/配置中心配置 |
| **Nacos 配置** | ❌ 不推荐 | ✅ 推荐 |
| **应用名称** | ✅ 推荐 | ❌ 不推荐 |

## 多环境配置

### 文件命名规则

```
application.yml              # 公共配置
application-dev.yml          # 开发环境
application-test.yml         # 测试环境
application-prod.yml         # 生产环境

bootstrap.yml                # 公共引导配置
bootstrap-dev.yml            # 开发环境引导
bootstrap-local.yml          # 本地环境引导
bootstrap-prod.yml           # 生产环境引导
```

### 激活环境

#### 方式一：配置文件指定

```yaml
# application.yml
spring:
  profiles:
    active: dev    # 激活 dev 环境
```

#### 方式二：启动参数

```bash
java -jar myapp.jar --spring.profiles.active=dev
```

#### 方式三：环境变量

```bash
export SPRING_PROFILES_ACTIVE=dev
java -jar myapp.jar
```

#### 方式四：IDEA 配置

```
Run → Edit Configurations → Active profiles: dev
```

## 配置加载顺序（重要）

```
1. bootstrap.yml
2. bootstrap-{profile}.yml
3. application.yml
4. application-{profile}.yml
```

**后加载的配置会覆盖先加载的！**

## 实际项目配置示例

### 项目结构

```
resources/
├── application.yml           # 应用名称、公共配置
├── application-dev.yml       # 开发环境数据库
├── application-prod.yml      # 生产环境数据库
├── bootstrap.yml             # Nacos 配置
├── bootstrap-dev.yml         # 开发环境 Nacos 地址
├── bootstrap-local.yml       # 本地环境 Nacos 地址
└── bootstrap-prod.yml        # 生产环境 Nacos 地址
```

### application.yml

```yaml
spring:
  application:
    name: user-service
  profiles:
    active: dev

server:
  port: 8081
```

### application-dev.yml

```yaml
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/tj_user
    username: root
    password: 123456
```

### application-prod.yml

```yaml
spring:
  datasource:
    url: jdbc:mysql://prod-mysql:3306/tj_user
    username: ${DB_USER}
    password: ${DB_PASSWORD}
```

### bootstrap.yml

```yaml
spring:
  cloud:
    nacos:
      config:
        file-extension: yaml
        shared-configs:
          - data-id: shared-redis.yaml
```

### bootstrap-dev.yml

```yaml
spring:
  cloud:
    nacos:
      server-addr: 127.0.0.1:8848
      discovery:
        namespace: dev
```

### bootstrap-local.yml

```yaml
spring:
  cloud:
    nacos:
      server-addr: 127.0.0.1:8848
      discovery:
        namespace: public
```

### bootstrap-prod.yml

```yaml
spring:
  cloud:
    nacos:
      server-addr: nacos-server:8848
      discovery:
        namespace: prod
```

## 最佳实践

### 1. application.yml 放什么？

- ✅ 应用名称（`spring.application.name`）
- ✅ 默认激活的环境（`spring.profiles.active`）
- ✅ 公共配置（端口、日志级别）

### 2. bootstrap.yml 放什么？

- ✅ Nacos 配置中心配置
- ✅ 配置加密相关
- ❌ 不要放 `spring.application.name`

### 3. 环境配置放什么？

- ✅ 数据库连接信息
- ✅ Nacos 服务器地址
- ✅ Redis、RabbitMQ 地址
- ✅ 各环境不同的参数

## 常见问题

### Q: 为什么配置了 bootstrap.yml 但没生效？

Spring Boot 3.x 需要添加依赖：

```xml
<dependency>
    <groupId>org.springframework.cloud</groupId>
    <artifactId>spring-cloud-starter-bootstrap</artifactId>
</dependency>
```

### Q: 配置被覆盖了怎么办？

检查加载顺序，后加载的配置会覆盖先加载的。

### Q: 如何查看实际生效的配置？

启动时添加参数：

```bash
java -jar myapp.jar --debug
```

或在 IDEA 中查看 `Environment` 标签页。
