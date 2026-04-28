#!/usr/bin/env python3
"""
为 GitHub Project 创建多个 View（按阶段分组）
使用方法: 
export GITHUB_TOKEN=your_token
python3 create_project_views.py
"""

import requests
import json
import os

# 配置
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
PROJECT_ID = "PVT_kwHOAyTQdc4BVqJ9"  # 您的 project ID

# GraphQL API endpoint
GRAPHQL_URL = "https://api.github.com/graphql"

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

def create_board_view(name, filters=None):
    """创建 Board 视图"""
    query = """
    mutation($projectId: ID!, $name: String!) {
        createProjectV2View(input: {
            projectId: $projectId,
            name: $name,
            layout: BOARD
        }) {
            projectView {
                id
                name
            }
        }
    }
    """
    
    variables = {
        "projectId": PROJECT_ID,
        "name": name
    }
    
    result = graphql_query(query, variables)
    return result

def main():
    if not GITHUB_TOKEN:
        print("❌ 错误: 请设置 GITHUB_TOKEN 环境变量")
        return
    
    print("🚀 为 Project 创建多个 View...\n")
    
    # 要创建的视图列表
    views = [
        {"name": "📋 全部任务", "description": "显示所有 Story"},
        {"name": "🏗️ 基础设施", "description": "基础设施阶段 (INFRA-001 ~ INFRA-010)"},
        {"name": "👤 用户服务", "description": "用户服务阶段 (USER-001 ~ USER-010)"},
        {"name": "📚 课程服务", "description": "课程服务阶段 (COURSE-001 ~ COURSE-010)"},
        {"name": "🛒 订单服务", "description": "订单服务阶段 (ORDER-001 ~ ORDER-010)"},
        {"name": "📖 学习服务", "description": "学习服务阶段 (LEARN-001 ~ LEARN-010)"},
        {"name": "📢 营销服务", "description": "营销服务阶段 (MARKET-001 ~ MARKET-010)"},
        {"name": "🚀 部署上线", "description": "部署上线阶段 (DEPLOY-001 ~ DEPLOY-010)"},
    ]
    
    for view in views:
        print(f"创建 View: {view['name']}...", end=" ")
        result = create_board_view(view['name'])
        if result.get("data", {}).get("createProjectV2View", {}).get("projectView", {}).get("id"):
            print(f"✅ 成功")
        else:
            print(f"❌ 失败: {result.get('errors', 'Unknown error')}")
    
    print(f"\n✅ View 创建完成!")
    print(f"\n📋 接下来:")
    print(f"   1. 访问 https://github.com/users/gaohaowen/projects/4")
    print(f"   2. 点击左上角的 View 下拉菜单切换不同视图")
    print(f"   3. 在每个视图中设置筛选条件（按标签筛选）")

if __name__ == "__main__":
    main()
