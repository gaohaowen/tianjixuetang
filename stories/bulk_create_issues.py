#!/usr/bin/env python3
"""
批量创建 GitHub Issues
使用方法: python3 bulk_create_issues.py
需要设置环境变量: export GITHUB_TOKEN=your_token
"""

import requests
import json
import time
import os

# 配置
REPO_OWNER = "gaohaowen"
REPO_NAME = "tianji-board"
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

# Story 数据
STORIES = [
    # 基础设施阶段 (10个)
    {"title": "[INFRA-001] 创建项目基础架构", "body": "## 描述\n初始化Spring Boot项目，配置Maven/Gradle构建工具，设置项目目录结构。\n\n## 验收标准\n- [ ] 创建tjxt-parent父项目\n- [ ] 配置Spring Boot 3.x依赖管理\n- [ ] 创建tjxt-common公共模块\n- [ ] 创建tjxt-api网关模块\n- [ ] 配置统一的编码规范(UTF-8)\n- [ ] 配置JDK 17编译环境\n\n## 预估工时\n2小时", "labels": ["基础设施", "高优先级"]},
    {"title": "[INFRA-002] 配置Nacos服务注册与发现", "body": "## 描述\n部署Nacos Server，配置服务注册中心，实现微服务自动注册与发现。\n\n## 验收标准\n- [ ] 部署Nacos Server 2.x\n- [ ] 配置Nacos持久化到MySQL\n- [ ] 集成Nacos Client到tjxt-api\n- [ ] 实现服务自动注册\n- [ ] 配置服务健康检查\n\n## 预估工时\n2小时", "labels": ["基础设施", "高优先级"]},
    {"title": "[INFRA-003] 配置Spring Cloud Gateway网关", "body": "## 描述\n搭建API网关，实现路由转发、负载均衡、限流等基础功能。\n\n## 验收标准\n- [ ] 集成Spring Cloud Gateway\n- [ ] 配置动态路由(从Nacos读取)\n- [ ] 实现负载均衡\n- [ ] 配置全局跨域处理\n- [ ] 实现基础限流功能\n\n## 预估工时\n2小时", "labels": ["基础设施", "高优先级"]},
    {"title": "[INFRA-004] 集成Sentinel流量控制", "body": "## 描述\n集成阿里巴巴Sentinel，实现熔断降级、流量控制、系统保护。\n\n## 验收标准\n- [ ] 部署Sentinel Dashboard\n- [ ] 集成Sentinel客户端\n- [ ] 配置流控规则\n- [ ] 配置降级规则\n- [ ] 配置热点参数限流\n\n## 预估工时\n2小时", "labels": ["基础设施", "中优先级"]},
    {"title": "[INFRA-005] 配置Seata分布式事务", "body": "## 描述\n部署Seata Server，实现分布式事务管理，确保数据一致性。\n\n## 验收标准\n- [ ] 部署Seata Server 1.7+\n- [ ] 配置Seata存储模式(db)\n- [ ] 创建undo_log表\n- [ ] 集成Seata客户端\n- [ ] 测试AT模式事务\n\n## 预估工时\n2小时", "labels": ["基础设施", "中优先级"]},
    {"title": "[INFRA-006] 搭建SkyWalking链路追踪", "body": "## 描述\n部署SkyWalking，实现全链路追踪和性能监控。\n\n## 验收标准\n- [ ] 部署SkyWalking OAP Server\n- [ ] 部署SkyWalking UI\n- [ ] 集成SkyWalking Agent\n- [ ] 配置日志收集\n- [ ] 验证链路追踪功能\n\n## 预估工时\n1.5小时", "labels": ["基础设施", "低优先级"]},
    {"title": "[INFRA-007] 配置XXL-JOB分布式调度", "body": "## 描述\n部署XXL-JOB调度中心，实现分布式任务调度。\n\n## 验收标准\n- [ ] 部署XXL-JOB Admin\n- [ ] 配置执行器\n- [ ] 创建示例任务\n- [ ] 测试任务调度\n- [ ] 配置任务告警\n\n## 预估工时\n1.5小时", "labels": ["基础设施", "中优先级"]},
    {"title": "[INFRA-008] 集成RocketMQ消息队列", "body": "## 描述\n部署RocketMQ，实现异步消息处理和解耦。\n\n## 验收标准\n- [ ] 部署RocketMQ NameServer\n- [ ] 部署RocketMQ Broker\n- [ ] 创建常用Topic\n- [ ] 集成RocketMQ客户端\n- [ ] 测试消息收发\n\n## 预估工时\n2小时", "labels": ["基础设施", "中优先级"]},
    {"title": "[INFRA-009] 配置Redis缓存集群", "body": "## 描述\n部署Redis Cluster，实现高可用缓存服务。\n\n## 验收标准\n- [ ] 部署Redis 7.x主从集群\n- [ ] 配置Redis持久化\n- [ ] 集成Spring Data Redis\n- [ ] 配置连接池\n- [ ] 测试缓存读写\n\n## 预估工时\n1.5小时", "labels": ["基础设施", "高优先级"]},
    {"title": "[INFRA-010] 配置MySQL主从复制", "body": "## 描述\n配置MySQL主从架构，实现读写分离和高可用。\n\n## 验收标准\n- [ ] 配置MySQL主库\n- [ ] 配置MySQL从库\n- [ ] 配置主从复制\n- [ ] 集成ShardingSphere读写分离\n- [ ] 验证数据同步\n\n## 预估工时\n2小时", "labels": ["基础设施", "高优先级"]},
]

def create_issue(title, body, labels):
    """创建单个 Issue"""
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
        print(f"✅ 创建成功: {title}")
        return True
    else:
        print(f"❌ 创建失败: {title}")
        print(f"   错误: {response.status_code} - {response.text}")
        return False

def main():
    if not GITHUB_TOKEN:
        print("错误: 请设置 GITHUB_TOKEN 环境变量")
        print("获取方法: https://github.com/settings/tokens")
        return
    
    print(f"开始创建 Issues 到 {REPO_OWNER}/{REPO_NAME}")
    print(f"总共 {len(STORIES)} 个 Story\n")
    
    success_count = 0
    for i, story in enumerate(STORIES, 1):
        print(f"[{i}/{len(STORIES)}] ", end="")
        if create_issue(story["title"], story["body"], story["labels"]):
            success_count += 1
        time.sleep(1)  # 避免触发速率限制
    
    print(f"\n完成! 成功创建 {success_count}/{len(STORIES)} 个 Issues")

if __name__ == "__main__":
    main()
