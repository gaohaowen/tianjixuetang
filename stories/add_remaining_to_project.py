#!/usr/bin/env python3
"""
将剩余的 Issues 添加到 GitHub Project
使用方法: 
export GITHUB_TOKEN=your_token
python3 add_remaining_to_project.py
"""

import requests
import json
import time
import os

# 配置
REPO_OWNER = "gaohaowen"
REPO_NAME = "tianji-board"
PROJECT_NUMBER = 4
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

# GraphQL API endpoint
GRAPHQL_URL = "https://api.github.com/graphql"

# 要添加的 Issues (新创建的50个)
ISSUES = [
    {"number": 21, "title": "[COURSE-001] 设计课程领域模型"},
    {"number": 22, "title": "[COURSE-002] 实现课程CRUD功能"},
    {"number": 23, "title": "[COURSE-003] 实现课程分类管理"},
    {"number": 24, "title": "[COURSE-004] 实现课程章节管理"},
    {"number": 25, "title": "[COURSE-005] 实现课程课时管理"},
    {"number": 26, "title": "[COURSE-006] 实现课程搜索功能"},
    {"number": 27, "title": "[COURSE-007] 实现课程评价系统"},
    {"number": 28, "title": "[COURSE-008] 实现课程收藏功能"},
    {"number": 29, "title": "[COURSE-009] 实现课程推荐算法"},
    {"number": 30, "title": "[COURSE-010] 实现课程内容审核"},
    {"number": 31, "title": "[ORDER-001] 设计订单领域模型"},
    {"number": 32, "title": "[ORDER-002] 实现购物车功能"},
    {"number": 33, "title": "[ORDER-003] 实现订单创建流程"},
    {"number": 34, "title": "[ORDER-004] 实现订单查询管理"},
    {"number": 35, "title": "[ORDER-005] 集成支付宝支付"},
    {"number": 36, "title": "[ORDER-006] 集成微信支付"},
    {"number": 37, "title": "[ORDER-007] 实现退款功能"},
    {"number": 38, "title": "[ORDER-008] 实现优惠券系统"},
    {"number": 39, "title": "[ORDER-009] 实现促销功能"},
    {"number": 40, "title": "[ORDER-010] 实现发票管理"},
    {"number": 41, "title": "[LEARN-001] 设计学习领域模型"},
    {"number": 42, "title": "[LEARN-002] 实现课程学习记录"},
    {"number": 43, "title": "[LEARN-003] 实现视频播放记录"},
    {"number": 44, "title": "[LEARN-004] 实现学习笔记功能"},
    {"number": 45, "title": "[LEARN-005] 实现课程问答功能"},
    {"number": 46, "title": "[LEARN-006] 实现学习统计"},
    {"number": 47, "title": "[LEARN-007] 实现证书功能"},
    {"number": 48, "title": "[LEARN-008] 实现作业系统"},
    {"number": 49, "title": "[LEARN-009] 实现考试系统"},
    {"number": 50, "title": "[LEARN-010] 实现学习路径"},
    {"number": 51, "title": "[MARKET-001] 实现Banner管理"},
    {"number": 52, "title": "[MARKET-002] 实现公告管理"},
    {"number": 53, "title": "[MARKET-003] 实现短信服务"},
    {"number": 54, "title": "[MARKET-004] 实现邮件服务"},
    {"number": 55, "title": "[MARKET-005] 实现积分系统"},
    {"number": 56, "title": "[MARKET-006] 实现邀请返利"},
    {"number": 57, "title": "[MARKET-007] 实现活动管理"},
    {"number": 58, "title": "[MARKET-008] 实现SEO优化"},
    {"number": 59, "title": "[MARKET-009] 实现分享功能"},
    {"number": 60, "title": "[MARKET-010] 实现数据统计"},
    {"number": 61, "title": "[DEPLOY-001] 编写Dockerfile"},
    {"number": 62, "title": "[DEPLOY-002] 编写K8s部署文件"},
    {"number": 63, "title": "[DEPLOY-003] 配置CI/CD流水线"},
    {"number": 64, "title": "[DEPLOY-004] 配置Nginx负载均衡"},
    {"number": 65, "title": "[DEPLOY-005] 配置域名和HTTPS"},
    {"number": 66, "title": "[DEPLOY-006] 配置日志收集"},
    {"number": 67, "title": "[DEPLOY-007] 配置监控告警"},
    {"number": 68, "title": "[DEPLOY-008] 编写部署文档"},
    {"number": 69, "title": "[DEPLOY-009] 性能压测"},
    {"number": 70, "title": "[DEPLOY-010] 上线 checklist"},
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

def main():
    if not GITHUB_TOKEN:
        print("❌ 错误: 请设置 GITHUB_TOKEN 环境变量")
        return
    
    # Project ID 已知
    project_id = "PVT_kwHOAyTQdc4BVqJ9"
    print(f"🚀 开始添加 {len(ISSUES)} 个 Issues 到 Project")
    print(f"📊 Project ID: {project_id}\n")
    
    success_count = 0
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
            success_count += 1
        else:
            print(f"❌ 失败: {result.get('errors', 'Unknown error')}")
        
        time.sleep(0.5)
    
    print(f"\n✅ 完成! 成功添加 {success_count}/{len(ISSUES)} 个 Issues 到 Project")

if __name__ == "__main__":
    main()
