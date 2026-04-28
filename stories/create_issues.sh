#!/bin/bash

# GitHub Issues 批量创建脚本
# 使用方法: ./create_issues.sh

REPO="gaohaowen/tianji-board"

echo "开始创建 Issues..."

# 基础设施阶段
g issue create --repo $REPO --title "[INFRA-001] 创建项目基础架构" --body "## 描述
初始化Spring Boot项目，配置Maven/Gradle构建工具，设置项目目录结构。

## 验收标准
- [ ] 创建tjxt-parent父项目
- [ ] 配置Spring Boot 3.x依赖管理
- [ ] 创建tjxt-common公共模块
- [ ] 创建tjxt-api网关模块
- [ ] 配置统一的编码规范(UTF-8)
- [ ] 配置JDK 17编译环境

## 预估工时
2小时" --label "基础设施,高优先级"

g issue create --repo $REPO --title "[INFRA-002] 配置Nacos服务注册与发现" --body "## 描述
部署Nacos Server，配置服务注册中心，实现微服务自动注册与发现。

## 验收标准
- [ ] 部署Nacos Server 2.x
- [ ] 配置Nacos持久化到MySQL
- [ ] 集成Nacos Client到tjxt-api
- [ ] 实现服务自动注册
- [ ] 配置服务健康检查

## 预估工时
2小时" --label "基础设施,高优先级"

g issue create --repo $REPO --title "[INFRA-003] 配置Spring Cloud Gateway网关" --body "## 描述
搭建API网关，实现路由转发、负载均衡、限流等基础功能。

## 验收标准
- [ ] 集成Spring Cloud Gateway
- [ ] 配置动态路由(从Nacos读取)
- [ ] 实现负载均衡
- [ ] 配置全局跨域处理
- [ ] 实现基础限流功能

## 预估工时
2小时" --label "基础设施,高优先级"

echo "基础设施阶段 Issues 创建完成！"
echo "继续创建其他阶段..."
