#!/usr/bin/env python3
"""
将现有 Issues 添加到 GitHub Project 并设置状态
使用方法: 
export GITHUB_TOKEN=your_token
python3 add_to_project.py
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

# GraphQL API endpoint
GRAPHQL_URL = "https://api.github.com/graphql"

# 要添加的 Issues (已创建的20个)
ISSUES = [
    {"number": 1, "title": "[INFRA-001] 创建项目基础架构", "status": "Todo"},
    {"number": 2, "title": "[INFRA-002] 配置Nacos服务注册与发现", "status": "Todo"},
    {"number": 3, "title": "[INFRA-003] 配置Spring Cloud Gateway网关", "status": "Todo"},
    {"number": 4, "title": "[INFRA-004] 集成Sentinel流量控制", "status": "Todo"},
    {"number": 5, "title": "[INFRA-005] 配置Seata分布式事务", "status": "Todo"},
    {"number": 6, "title": "[INFRA-006] 搭建SkyWalking链路追踪", "status": "Todo"},
    {"number": 7, "title": "[INFRA-007] 配置XXL-JOB分布式调度", "status": "Todo"},
    {"number": 8, "title": "[INFRA-008] 集成RocketMQ消息队列", "status": "Todo"},
    {"number": 9, "title": "[INFRA-009] 配置Redis缓存集群", "status": "Todo"},
    {"number": 10, "title": "[INFRA-010] 配置MySQL主从复制", "status": "Todo"},
    {"number": 11, "title": "[USER-001] 设计用户领域模型", "status": "Todo"},
    {"number": 12, "title": "[USER-002] 实现用户注册功能", "status": "Todo"},
    {"number": 13, "title": "[USER-003] 实现用户登录功能", "status": "Todo"},
    {"number": 14, "title": "[USER-004] 实现JWT认证机制", "status": "Todo"},
    {"number": 15, "title": "[USER-005] 实现用户密码管理", "status": "Todo"},
    {"number": 16, "title": "[USER-006] 实现用户资料管理", "status": "Todo"},
    {"number": 17, "title": "[USER-007] 实现RBAC权限模型", "status": "Todo"},
    {"number": 18, "title": "[USER-008] 实现教师资质认证", "status": "Todo"},
    {"number": 19, "title": "[USER-009] 实现用户行为日志", "status": "Todo"},
    {"number": 20, "title": "[USER-010] 实现用户消息通知", "status": "Todo"},
]

def graphql_query(query, variables=None):
    """执行 GraphQL 查询"""
    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {"query": query}
    if variables:
        data["variables"] = variables
    
    response = requests.post(GRAPHQL_URL, headers=headers, json=data)
    return response.json()

def get_project_info():
    """获取 Project 信息"""
    query = """
    query {
        user(login: "%s") {
            projectV2(number: %d) {
                id
                fields(first: 20) {
                    nodes {
                        ... on ProjectV2SingleSelectField {
                            id
                            name
                            options {
                                id
                                name
                            }
                        }
                    }
                }
            }
        }
    }
    """ % (REPO_OWNER, PROJECT_NUMBER)
    
    result = graphql_query(query)
    return result

def add_issue_to_project(issue_id, project_id):
    """将 Issue 添加到 Project"""
    query = """
    mutation($projectId: ID!, $contentId: ID!) {
        addProjectV2ItemById(input: {projectId: $projectId, contentId: $contentId}) {
            item {
                id
            }
        }
    }
    """
    
    variables = {
        "projectId": project_id,
        "contentId": issue_id
    }
    
    result = graphql_query(query, variables)
    return result

def get_issue_node_id(issue_number):
    """获取 Issue 的 Node ID"""
    query = """
    query {
        repository(owner: "%s", name: "%s") {
            issue(number: %d) {
                id
            }
        }
    }
    """ % (REPO_OWNER, REPO_NAME, issue_number)
    
    result = graphql_query(query)
    return result.get("data", {}).get("repository", {}).get("issue", {}).get("id")

def main():
    if not GITHUB_TOKEN:
        print("❌ 错误: 请设置 GITHUB_TOKEN 环境变量")
        return
    
    print("🔍 获取 Project 信息...")
    project_info = get_project_info()
    print(json.dumps(project_info, indent=2))
    
    project_id = project_info.get("data", {}).get("user", {}).get("projectV2", {}).get("id")
    if not project_id:
        print("❌ 无法获取 Project ID")
        return
    
    print(f"✅ Project ID: {project_id}\n")
    
    print("📝 添加 Issues 到 Project...")
    for issue in ISSUES:
        print(f"处理: {issue['title']}...", end=" ")
        
        # 获取 Issue Node ID
        issue_node_id = get_issue_node_id(issue["number"])
        if not issue_node_id:
            print(f"❌ 无法获取 Issue #{issue['number']} 的 Node ID")
            continue
        
        # 添加到 Project
        result = add_issue_to_project(issue_node_id, project_id)
        if result.get("data", {}).get("addProjectV2ItemById", {}).get("item", {}).get("id"):
            print(f"✅ 已添加")
        else:
            print(f"❌ 失败: {result.get('errors', 'Unknown error')}")
        
        time.sleep(0.5)

if __name__ == "__main__":
    main()
