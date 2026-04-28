# JAR 与 WAR 区别

## 基本概念

| 特性 | JAR | WAR |
|------|-----|-----|
| **全称** | Java Archive | Web Application Archive |
| **用途** | Java 应用程序/库 | Web 应用程序 |
| **内容** | 类文件、资源文件 | Servlet、JSP、HTML、JS、CSS |
| **运行环境** | JVM | Servlet 容器（Tomcat/Jetty）|

## 文件结构对比

### JAR 结构
```
myapp.jar
├── META-INF/
│   └── MANIFEST.MF
├── com/
│   └── example/
│       └── MyClass.class
└── application.properties
```

### WAR 结构
```
myapp.war
├── META-INF/
│   └── MANIFEST.MF
├── WEB-INF/
│   ├── classes/          # 编译后的类文件
│   ├── lib/              # 依赖的 JAR
│   └── web.xml           # Web 配置
├── index.html
├── css/
├── js/
└── images/
```

## 使用场景

### 什么时候用 JAR？
- **Spring Boot 项目**（推荐）
- 内嵌 Tomcat，独立运行
- 微服务架构
- 命令行工具
- 公共库/组件

```bash
# 运行 JAR
java -jar myapp.jar
```

### 什么时候用 WAR？
- 传统 Java Web 项目
- 需要部署到外部 Tomcat
- 多应用共享一个 Tomcat
- 企业级应用服务器（WebLogic/WebSphere）

```bash
# 部署 WAR 到 Tomcat
# 放到 tomcat/webapps/ 目录
```

## Spring Boot 的打包方式

### 1. JAR 方式（推荐）
```xml
<packaging>jar</packaging>

<build>
    <plugins>
        <plugin>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-maven-plugin</artifactId>
        </plugin>
    </plugins>
</build>
```

### 2. WAR 方式
```xml
<packaging>war</packaging>

<dependencies>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-tomcat</artifactId>
        <scope>provided</scope>
    </dependency>
</dependencies>
```

## 对比总结

| 对比项 | JAR | WAR |
|--------|-----|-----|
| **部署方式** | `java -jar` 直接运行 | 放到 Tomcat webapps |
| **Tomcat** | 内嵌 | 外部 |
| **灵活性** | 高，独立部署 | 低，依赖容器 |
| **微服务** | ✅ 适合 | ❌ 不适合 |
| **云原生** | ✅ 适合 | ❌ 不适合 |
| **传统项目** | ✅ 可用 | ✅ 适合 |

## 现代项目推荐

**Spring Boot 项目统一用 JAR！**

优点：
1. 部署简单，一条命令启动
2. 内嵌 Tomcat，无需外部配置
3. 适合 Docker 容器化
4. 适合 Kubernetes 编排
5. 适合微服务架构
