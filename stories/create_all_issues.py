#!/usr/bin/env python3
"""
批量创建 GitHub Issues 并关联到 Project
使用方法: 
1. 获取 GitHub Token: https://github.com/settings/tokens (勾选 repo 和 project 权限)
2. 设置环境变量: export GITHUB_TOKEN=your_token
3. 运行: python3 create_all_issues.py
"""

import requests
import json
import time
import os

# 配置
REPO_OWNER = "gaohaowen"
REPO_NAME = "tianji-board"
PROJECT_NUMBER = 4  # 您的 project number
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

# 所有 60 个 Story
STORIES = [
    # ========== 基础设施阶段 (10个) ==========
    {"title": "[INFRA-001] 创建项目基础架构", "body": "## 描述\n初始化Spring Boot项目，配置Maven/Gradle构建工具，设置项目目录结构。\n\n## 验收标准\n- [ ] 创建tjxt-parent父项目\n- [ ] 配置Spring Boot 3.x依赖管理\n- [ ] 创建tjxt-common公共模块\n- [ ] 创建tjxt-api网关模块\n- [ ] 配置统一的编码规范(UTF-8)\n- [ ] 配置JDK 17编译环境\n\n## 预估工时\n2小时", "labels": ["基础设施", "高优先级"], "phase": "基础设施"},
    {"title": "[INFRA-002] 配置Nacos服务注册与发现", "body": "## 描述\n部署Nacos Server，配置服务注册中心，实现微服务自动注册与发现。\n\n## 验收标准\n- [ ] 部署Nacos Server 2.x\n- [ ] 配置Nacos持久化到MySQL\n- [ ] 集成Nacos Client到tjxt-api\n- [ ] 实现服务自动注册\n- [ ] 配置服务健康检查\n\n## 预估工时\n2小时", "labels": ["基础设施", "高优先级"], "phase": "基础设施"},
    {"title": "[INFRA-003] 配置Spring Cloud Gateway网关", "body": "## 描述\n搭建API网关，实现路由转发、负载均衡、限流等基础功能。\n\n## 验收标准\n- [ ] 集成Spring Cloud Gateway\n- [ ] 配置动态路由(从Nacos读取)\n- [ ] 实现负载均衡\n- [ ] 配置全局跨域处理\n- [ ] 实现基础限流功能\n\n## 预估工时\n2小时", "labels": ["基础设施", "高优先级"], "phase": "基础设施"},
    {"title": "[INFRA-004] 集成Sentinel流量控制", "body": "## 描述\n集成阿里巴巴Sentinel，实现熔断降级、流量控制、系统保护。\n\n## 验收标准\n- [ ] 部署Sentinel Dashboard\n- [ ] 集成Sentinel客户端\n- [ ] 配置流控规则\n- [ ] 配置降级规则\n- [ ] 配置热点参数限流\n\n## 预估工时\n2小时", "labels": ["基础设施", "中优先级"], "phase": "基础设施"},
    {"title": "[INFRA-005] 配置Seata分布式事务", "body": "## 描述\n部署Seata Server，实现分布式事务管理，确保数据一致性。\n\n## 验收标准\n- [ ] 部署Seata Server 1.7+\n- [ ] 配置Seata存储模式(db)\n- [ ] 创建undo_log表\n- [ ] 集成Seata客户端\n- [ ] 测试AT模式事务\n\n## 预估工时\n2小时", "labels": ["基础设施", "中优先级"], "phase": "基础设施"},
    {"title": "[INFRA-006] 搭建SkyWalking链路追踪", "body": "## 描述\n部署SkyWalking，实现全链路追踪和性能监控。\n\n## 验收标准\n- [ ] 部署SkyWalking OAP Server\n- [ ] 部署SkyWalking UI\n- [ ] 集成SkyWalking Agent\n- [ ] 配置日志收集\n- [ ] 验证链路追踪功能\n\n## 预估工时\n1.5小时", "labels": ["基础设施", "低优先级"], "phase": "基础设施"},
    {"title": "[INFRA-007] 配置XXL-JOB分布式调度", "body": "## 描述\n部署XXL-JOB调度中心，实现分布式任务调度。\n\n## 验收标准\n- [ ] 部署XXL-JOB Admin\n- [ ] 配置执行器\n- [ ] 创建示例任务\n- [ ] 测试任务调度\n- [ ] 配置任务告警\n\n## 预估工时\n1.5小时", "labels": ["基础设施", "中优先级"], "phase": "基础设施"},
    {"title": "[INFRA-008] 集成RocketMQ消息队列", "body": "## 描述\n部署RocketMQ，实现异步消息处理和解耦。\n\n## 验收标准\n- [ ] 部署RocketMQ NameServer\n- [ ] 部署RocketMQ Broker\n- [ ] 创建常用Topic\n- [ ] 集成RocketMQ客户端\n- [ ] 测试消息收发\n\n## 预估工时\n2小时", "labels": ["基础设施", "中优先级"], "phase": "基础设施"},
    {"title": "[INFRA-009] 配置Redis缓存集群", "body": "## 描述\n部署Redis Cluster，实现高可用缓存服务。\n\n## 验收标准\n- [ ] 部署Redis 7.x主从集群\n- [ ] 配置Redis持久化\n- [ ] 集成Spring Data Redis\n- [ ] 配置连接池\n- [ ] 测试缓存读写\n\n## 预估工时\n1.5小时", "labels": ["基础设施", "高优先级"], "phase": "基础设施"},
    {"title": "[INFRA-010] 配置MySQL主从复制", "body": "## 描述\n配置MySQL主从架构，实现读写分离和高可用。\n\n## 验收标准\n- [ ] 配置MySQL主库\n- [ ] 配置MySQL从库\n- [ ] 配置主从复制\n- [ ] 集成ShardingSphere读写分离\n- [ ] 验证数据同步\n\n## 预估工时\n2小时", "labels": ["基础设施", "高优先级"], "phase": "基础设施"},
    
    # ========== 用户服务阶段 (10个) ==========
    {"title": "[USER-001] 设计用户领域模型", "body": "## 描述\n设计用户、角色、权限领域模型，创建数据库表结构。\n\n## 验收标准\n- [ ] 设计用户表(tj_user)\n- [ ] 设计角色表(tj_role)\n- [ ] 设计权限表(tj_permission)\n- [ ] 设计用户角色关联表\n- [ ] 设计角色权限关联表\n- [ ] 编写DDL脚本\n\n## 预估工时\n1.5小时", "labels": ["用户服务", "高优先级"], "phase": "用户服务"},
    {"title": "[USER-002] 实现用户注册功能", "body": "## 描述\n实现用户注册接口，包括参数校验、密码加密、验证码校验。\n\n## 验收标准\n- [ ] 创建用户注册DTO\n- [ ] 实现参数校验(手机号格式、密码强度)\n- [ ] 集成验证码校验\n- [ ] 密码BCrypt加密存储\n- [ ] 防止重复注册\n- [ ] 单元测试覆盖\n\n## 预估工时\n1.5小时", "labels": ["用户服务", "高优先级"], "phase": "用户服务"},
    {"title": "[USER-003] 实现用户登录功能", "body": "## 描述\n实现用户登录接口，支持手机号+密码登录，返回JWT Token。\n\n## 验收标准\n- [ ] 创建登录DTO\n- [ ] 实现登录校验\n- [ ] 集成JWT生成Token\n- [ ] 实现Token刷新机制\n- [ ] 记录登录日志\n- [ ] 单元测试覆盖\n\n## 预估工时\n1.5小时", "labels": ["用户服务", "高优先级"], "phase": "用户服务"},
    {"title": "[USER-004] 实现JWT认证机制", "body": "## 描述\n实现基于JWT的认证机制，包括Token生成、验证、刷新。\n\n## 验收标准\n- [ ] 集成jjwt库\n- [ ] 实现Token生成工具\n- [ ] 实现Token验证拦截器\n- [ ] 实现Token刷新接口\n- [ ] 配置Token过期时间\n- [ ] 处理Token黑名单\n\n## 预估工时\n1.5小时", "labels": ["用户服务", "高优先级"], "phase": "用户服务"},
    {"title": "[USER-005] 实现用户密码管理", "body": "## 描述\n实现密码修改、重置功能，包含安全校验。\n\n## 验收标准\n- [ ] 实现密码修改接口\n- [ ] 实现忘记密码接口\n- [ ] 集成短信验证码\n- [ ] 密码强度校验\n- [ ] 历史密码检查\n- [ ] 安全日志记录\n\n## 预估工时\n1.5小时", "labels": ["用户服务", "中优先级"], "phase": "用户服务"},
    {"title": "[USER-006] 实现用户资料管理", "body": "## 描述\n实现用户基本信息、头像、个人简介的查询和修改。\n\n## 验收标准\n- [ ] 实现用户信息查询接口\n- [ ] 实现用户信息修改接口\n- [ ] 实现头像上传接口\n- [ ] 集成OSS存储头像\n- [ ] 参数校验和脱敏\n\n## 预估工时\n1.5小时", "labels": ["用户服务", "中优先级"], "phase": "用户服务"},
    {"title": "[USER-007] 实现RBAC权限模型", "body": "## 描述\n实现基于角色的权限控制，支持角色和权限的动态配置。\n\n## 验收标准\n- [ ] 实现角色CRUD接口\n- [ ] 实现权限CRUD接口\n- [ ] 实现角色分配接口\n- [ ] 实现权限分配接口\n- [ ] 实现权限校验注解\n- [ ] 权限缓存到Redis\n\n## 预估工时\n2小时", "labels": ["用户服务", "高优先级"], "phase": "用户服务"},
    {"title": "[USER-008] 实现教师资质认证", "body": "## 描述\n实现教师资质申请和审核流程。\n\n## 验收标准\n- [ ] 设计教师资质表\n- [ ] 实现资质申请接口\n- [ ] 实现资料上传功能\n- [ ] 实现审核流程\n- [ ] 实现资质查询接口\n- [ ] 审核状态通知\n\n## 预估工时\n2小时", "labels": ["用户服务", "中优先级"], "phase": "用户服务"},
    {"title": "[USER-009] 实现用户行为日志", "body": "## 描述\n记录用户关键操作日志，支持审计。\n\n## 验收标准\n- [ ] 设计操作日志表\n- [ ] 实现日志记录注解\n- [ ] 实现AOP日志拦截\n- [ ] 异步记录日志\n- [ ] 实现日志查询接口\n- [ ] 日志定期归档\n\n## 预估工时\n1.5小时", "labels": ["用户服务", "低优先级"], "phase": "用户服务"},
    {"title": "[USER-010] 实现用户消息通知", "body": "## 描述\n实现站内消息通知系统。\n\n## 验收标准\n- [ ] 设计消息表\n- [ ] 实现消息发送接口\n- [ ] 实现消息查询接口\n- [ ] 实现消息已读功能\n- [ ] 未读消息计数\n- [ ] 消息推送(RocketMQ)\n\n## 预估工时\n1.5小时", "labels": ["用户服务", "低优先级"], "phase": "用户服务"},
]

def create_label(label_name, color):
    """创建标签"""
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/labels"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    data = {
        "name": label_name,
        "color": color
    }
    
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 201:
        print(f"✅ 创建标签: {label_name}")
        return True
    elif response.status_code == 422:
        print(f"⚠️ 标签已存在: {label_name}")
        return True
    else:
        print(f"❌ 创建标签失败: {label_name} - {response.status_code}")
        return False

def create_issue(title, body, labels):
    """创建 Issue"""
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/issues"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    data = {
        "title": title,
        "body": body,
        "labels": labels
    }
    
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 201:
        issue_number = response.json().get("number")
        print(f"✅ 创建 Issue: {title} (#{issue_number})")
        return issue_number
    else:
        print(f"❌ 创建 Issue 失败: {title} - {response.status_code}")
        print(f"   错误: {response.text}")
        return None

def main():
    if not GITHUB_TOKEN:
        print("❌ 错误: 请设置 GITHUB_TOKEN 环境变量")
        print("获取方法: https://github.com/settings/tokens")
        print("需要勾选: repo 权限")
        return
    
    print(f"🚀 开始创建 Issues 到 {REPO_OWNER}/{REPO_NAME}")
    print(f"📊 总共 {len(STORIES)} 个 Story\n")
    
    # 先创建所有需要的标签
    print("🏷️ 创建标签...")
    labels_to_create = {
        "基础设施": "0052CC",
        "用户服务": "5319E7",
        "课程服务": "0E8A16",
        "订单服务": "FEF2C0",
        "学习服务": "D93F0B",
        "营销服务": "B60205",
        "部署上线": "1D76DB",
        "高优先级": "FF0000",
        "中优先级": "FFAA00",
        "低优先级": "00AA00"
    }
    
    for label_name, color in labels_to_create.items():
        create_label(label_name, color)
    
    print("\n📝 创建 Issues...")
    success_count = 0
    for i, story in enumerate(STORIES, 1):
        print(f"[{i}/{len(STORIES)}] ", end="")
        issue_number = create_issue(story["title"], story["body"], story["labels"])
        if issue_number:
            success_count += 1
        time.sleep(1)  # 避免触发速率限制
    
    print(f"\n✅ 完成! 成功创建 {success_count}/{len(STORIES)} 个 Issues")
    print(f"\n📋 接下来:")
    print(f"   1. 访问 https://github.com/{REPO_OWNER}/{REPO_NAME}/issues 查看所有 Issues")
    print(f"   2. 在 Project 看板中点击 '+' 添加这些 Issues")

if __name__ == "__main__":
    main()
