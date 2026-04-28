# Nacos 配置与排除

## 问题1：不配置 Nacos 地址会报错吗？

**会报错！** 如果项目依赖了 Nacos，但没有配置地址，启动时会报错：

```
Application failed to connect to Nacos server: "null"
```

或者：

```
No spring.config.import property has been defined
```

## 问题2：如何排除 Nacos？

### 方法一：排除依赖（推荐）

在 pom.xml 中排除 Nacos 自动配置：

```xml
<dependency>
    <groupId>com.alibaba.cloud</groupId>
    <artifactId>spring-cloud-starter-alibaba-nacos-discovery</artifactId>
    <exclusions>
        <exclusion>
            <groupId>com.alibaba.nacos</groupId>
            <artifactId>nacos-client</artifactId>
        </exclusion>
    </exclusions>
</dependency>
```

### 方法二：禁用 Nacos 自动配置

在启动类上排除：

```java
@SpringBootApplication(exclude = {
    NacosDiscoveryAutoConfiguration.class,
    NacosConfigAutoConfiguration.class
})
public class MyApplication {
    public static void main(String[] args) {
        SpringApplication.run(MyApplication.class, args);
    }
}
```

### 方法三：配置文件禁用

在 application.yml 中：

```yaml
spring:
  cloud:
    nacos:
      discovery:
        enabled: false      # 禁用服务发现
      config:
        enabled: false      # 禁用配置中心
```

## 问题3：配置 Nacos 地址

### 方式一：bootstrap.yml（推荐）

```yaml
spring:
  cloud:
    nacos:
      server-addr: 127.0.0.1:8848
```

### 方式二：application.yml

```yaml
spring:
  cloud:
    nacos:
      server-addr: 127.0.0.1:8848
```

### 方式三：环境变量

```bash
export NACOS_SERVER_ADDR=127.0.0.1:8848
```

### 方式四：启动参数

```bash
java -jar myapp.jar --spring.cloud.nacos.server-addr=127.0.0.1:8848
```

## 配置优先级

```
启动参数 > 环境变量 > application.yml > bootstrap.yml
```

## 开发环境 vs 生产环境

### 开发环境配置（bootstrap-dev.yml）

```yaml
spring:
  cloud:
    nacos:
      server-addr: 127.0.0.1:8848
      discovery:
        namespace: public
        group: DEFAULT_GROUP
```

### 生产环境配置（bootstrap-prod.yml）

```yaml
spring:
  cloud:
    nacos:
      server-addr: nacos-server:8848
      discovery:
        namespace: prod-namespace
        group: PROD_GROUP
```

## 常见问题

### Q: 配置了地址还是连不上？

检查：
1. Nacos 服务是否启动
2. 地址和端口是否正确
3. 防火墙是否放行
4. 命名空间和分组是否正确

### Q: 不想用 Nacos 配置中心，只用服务发现？

```yaml
spring:
  cloud:
    nacos:
      discovery:
        enabled: true
        server-addr: 127.0.0.1:8848
      config:
        enabled: false      # 禁用配置中心
```

### Q: 完全不用 Nacos？

直接删除 pom.xml 中的 Nacos 依赖！
