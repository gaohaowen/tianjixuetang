#!/usr/bin/env python3
"""
批量创建剩余的 GitHub Issues (40个)
使用方法: 
export GITHUB_TOKEN=your_token
python3 create_remaining_issues.py
"""

import requests
import json
import time
import os

# 配置
REPO_OWNER = "gaohaowen"
REPO_NAME = "tianji-board"
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

# 剩余的 40 个 Story
STORIES = [
    # ========== 课程服务阶段 (10个) ==========
    {"title": "[COURSE-001] 设计课程领域模型", "body": "## 描述\n设计课程、章节、课时领域模型和数据库表。\n\n## 验收标准\n- [ ] 设计课程表(tj_course)\n- [ ] 设计章节表(tj_chapter)\n- [ ] 设计课时表(tj_section)\n- [ ] 设计课程分类表\n- [ ] 设计课程标签表\n- [ ] 编写DDL脚本\n\n## 预估工时\n1.5小时", "labels": ["课程服务", "高优先级"], "phase": "课程服务"},
    {"title": "[COURSE-002] 实现课程CRUD功能", "body": "## 描述\n实现课程的创建、查询、修改、删除功能。\n\n## 验收标准\n- [ ] 实现课程创建接口\n- [ ] 实现课程分页查询\n- [ ] 实现课程详情查询\n- [ ] 实现课程修改接口\n- [ ] 实现课程删除接口(软删除)\n- [ ] 数据权限控制\n\n## 预估工时\n1.5小时", "labels": ["课程服务", "高优先级"], "phase": "课程服务"},
    {"title": "[COURSE-003] 实现课程分类管理", "body": "## 描述\n实现课程分类的层级管理和查询。\n\n## 验收标准\n- [ ] 实现分类CRUD接口\n- [ ] 实现树形结构查询\n- [ ] 实现分类排序\n- [ ] 分类缓存到Redis\n- [ ] 分类统计功能\n\n## 预估工时\n1.5小时", "labels": ["课程服务", "中优先级"], "phase": "课程服务"},
    {"title": "[COURSE-004] 实现课程章节管理", "body": "## 描述\n实现课程章节的增删改查和排序。\n\n## 验收标准\n- [ ] 实现章节创建接口\n- [ ] 实现章节排序调整\n- [ ] 实现章节批量操作\n- [ ] 章节与课程关联\n- [ ] 数据完整性校验\n\n## 预估工时\n1.5小时", "labels": ["课程服务", "高优先级"], "phase": "课程服务"},
    {"title": "[COURSE-005] 实现课程课时管理", "body": "## 描述\n实现课时的增删改查，支持视频、文档等多种类型。\n\n## 验收标准\n- [ ] 实现课时创建接口\n- [ ] 支持视频课时\n- [ ] 支持文档课时\n- [ ] 实现课时排序\n- [ ] 课时试看设置\n- [ ] 学习时长统计\n\n## 预估工时\n2小时", "labels": ["课程服务", "高优先级"], "phase": "课程服务"},
    {"title": "[COURSE-006] 实现课程搜索功能", "body": "## 描述\n实现课程的多维度搜索和筛选。\n\n## 验收标准\n- [ ] 集成Elasticsearch\n- [ ] 实现课程数据同步\n- [ ] 实现关键词搜索\n- [ ] 实现多条件筛选\n- [ ] 实现搜索结果排序\n- [ ] 搜索建议功能\n\n## 预估工时\n2小时", "labels": ["课程服务", "中优先级"], "phase": "课程服务"},
    {"title": "[COURSE-007] 实现课程评价系统", "body": "## 描述\n实现课程的评价和评分功能。\n\n## 验收标准\n- [ ] 设计评价表\n- [ ] 实现评价提交接口\n- [ ] 实现评价查询接口\n- [ ] 实现评分统计\n- [ ] 评价审核功能\n- [ ] 防止重复评价\n\n## 预估工时\n1.5小时", "labels": ["课程服务", "中优先级"], "phase": "课程服务"},
    {"title": "[COURSE-008] 实现课程收藏功能", "body": "## 描述\n实现用户的课程收藏功能。\n\n## 验收标准\n- [ ] 设计收藏表\n- [ ] 实现收藏/取消收藏\n- [ ] 实现收藏列表查询\n- [ ] 收藏数量统计\n- [ ] 收藏状态查询\n\n## 预估工时\n1小时", "labels": ["课程服务", "低优先级"], "phase": "课程服务"},
    {"title": "[COURSE-009] 实现课程推荐算法", "body": "## 描述\n基于用户行为实现课程推荐。\n\n## 验收标准\n- [ ] 收集用户行为数据\n- [ ] 实现协同过滤算法\n- [ ] 实现热门课程推荐\n- [ ] 实现个性化推荐\n- [ ] 推荐结果缓存\n\n## 预估工时\n2小时", "labels": ["课程服务", "低优先级"], "phase": "课程服务"},
    {"title": "[COURSE-010] 实现课程内容审核", "body": "## 描述\n实现课程内容的审核流程。\n\n## 验收标准\n- [ ] 设计审核流程\n- [ ] 实现提交审核接口\n- [ ] 实现审核处理接口\n- [ ] 审核状态流转\n- [ ] 审核记录查询\n\n## 预估工时\n1.5小时", "labels": ["课程服务", "中优先级"], "phase": "课程服务"},
    
    # ========== 订单服务阶段 (10个) ==========
    {"title": "[ORDER-001] 设计订单领域模型", "body": "## 描述\n设计订单、订单项、支付记录领域模型。\n\n## 验收标准\n- [ ] 设计订单主表(tj_order)\n- [ ] 设计订单项表(tj_order_item)\n- [ ] 设计支付记录表\n- [ ] 设计购物车表\n- [ ] 编写DDL脚本\n\n## 预估工时\n1.5小时", "labels": ["订单服务", "高优先级"], "phase": "订单服务"},
    {"title": "[ORDER-002] 实现购物车功能", "body": "## 描述\n实现课程加入购物车、查询、删除功能。\n\n## 验收标准\n- [ ] 实现加入购物车\n- [ ] 实现购物车查询\n- [ ] 实现购物车删除\n- [ ] 实现购物车清空\n- [ ] 购物车数据存储Redis\n- [ ] 购物车选中计算\n\n## 预估工时\n1.5小时", "labels": ["订单服务", "高优先级"], "phase": "订单服务"},
    {"title": "[ORDER-003] 实现订单创建流程", "body": "## 描述\n实现从购物车创建订单的完整流程。\n\n## 验收标准\n- [ ] 实现订单创建接口\n- [ ] 库存预占检查\n- [ ] 计算订单金额\n- [ ] 生成唯一订单号\n- [ ] 订单超时取消(XXL-JOB)\n- [ ] 分布式事务(Seata)\n\n## 预估工时\n2小时", "labels": ["订单服务", "高优先级"], "phase": "订单服务"},
    {"title": "[ORDER-004] 实现订单查询管理", "body": "## 描述\n实现订单的查询、取消、删除功能。\n\n## 验收标准\n- [ ] 实现订单列表查询\n- [ ] 实现订单详情查询\n- [ ] 实现订单取消接口\n- [ ] 实现订单删除接口\n- [ ] 订单状态流转校验\n- [ ] 数据权限控制\n\n## 预估工时\n1.5小时", "labels": ["订单服务", "高优先级"], "phase": "订单服务"},
    {"title": "[ORDER-005] 集成支付宝支付", "body": "## 描述\n集成支付宝SDK，实现支付功能。\n\n## 验收标准\n- [ ] 集成支付宝SDK\n- [ ] 实现支付下单接口\n- [ ] 实现支付回调处理\n- [ ] 实现订单状态同步\n- [ ] 支付结果查询\n- [ ] 支付安全校验\n\n## 预估工时\n2小时", "labels": ["订单服务", "高优先级"], "phase": "订单服务"},
    {"title": "[ORDER-006] 集成微信支付", "body": "## 描述\n集成微信支付SDK，实现支付功能。\n\n## 验收标准\n- [ ] 集成微信支付SDK\n- [ ] 实现统一下单接口\n- [ ] 实现支付回调处理\n- [ ] 实现订单状态同步\n- [ ] 支持Native支付\n- [ ] 支持JSAPI支付\n\n## 预估工时\n2小时", "labels": ["订单服务", "高优先级"], "phase": "订单服务"},
    {"title": "[ORDER-007] 实现退款功能", "body": "## 描述\n实现订单退款流程。\n\n## 验收标准\n- [ ] 实现退款申请接口\n- [ ] 实现退款审核流程\n- [ ] 调用第三方支付退款\n- [ ] 退款状态同步\n- [ ] 退款记录查询\n- [ ] 原路退回处理\n\n## 预估工时\n1.5小时", "labels": ["订单服务", "中优先级"], "phase": "订单服务"},
    {"title": "[ORDER-008] 实现优惠券系统", "body": "## 描述\n实现优惠券的创建、发放、使用功能。\n\n## 验收标准\n- [ ] 设计优惠券表\n- [ ] 实现优惠券CRUD\n- [ ] 实现优惠券领取\n- [ ] 实现优惠券使用\n- [ ] 优惠券核销校验\n- [ ] 优惠券过期处理\n\n## 预估工时\n2小时", "labels": ["订单服务", "中优先级"], "phase": "订单服务"},
    {"title": "[ORDER-009] 实现促销功能", "body": "## 描述\n实现限时折扣、满减等促销活动。\n\n## 验收标准\n- [ ] 设计促销活动表\n- [ ] 实现促销CRUD\n- [ ] 实现限时折扣\n- [ ] 实现满减活动\n- [ ] 促销规则引擎\n- [ ] 促销效果统计\n\n## 预估工时\n2小时", "labels": ["订单服务", "低优先级"], "phase": "订单服务"},
    {"title": "[ORDER-010] 实现发票管理", "body": "## 描述\n实现电子发票申请和管理。\n\n## 验收标准\n- [ ] 设计发票表\n- [ ] 实现发票申请\n- [ ] 集成第三方开票\n- [ ] 发票状态查询\n- [ ] 发票下载功能\n\n## 预估工时\n1.5小时", "labels": ["订单服务", "低优先级"], "phase": "订单服务"},
    
    # ========== 学习服务阶段 (10个) ==========
    {"title": "[LEARN-001] 设计学习领域模型", "body": "## 描述\n设计学习记录、学习进度、笔记领域模型。\n\n## 验收标准\n- [ ] 设计学习记录表\n- [ ] 设计学习进度表\n- [ ] 设计笔记表\n- [ ] 设计问答表\n- [ ] 编写DDL脚本\n\n## 预估工时\n1.5小时", "labels": ["学习服务", "高优先级"], "phase": "学习服务"},
    {"title": "[LEARN-002] 实现课程学习记录", "body": "## 描述\n实现课程学习记录和进度跟踪。\n\n## 验收标准\n- [ ] 实现学习记录创建\n- [ ] 实现学习进度更新\n- [ ] 实现最近学习查询\n- [ ] 学习时长统计\n- [ ] 学习进度百分比\n\n## 预估工时\n1.5小时", "labels": ["学习服务", "高优先级"], "phase": "学习服务"},
    {"title": "[LEARN-003] 实现视频播放记录", "body": "## 描述\n实现视频播放进度记录和断点续播。\n\n## 验收标准\n- [ ] 记录播放进度\n- [ ] 实现断点续播\n- [ ] 播放时长统计\n- [ ] 播放完成标记\n- [ ] 批量进度上报\n\n## 预估工时\n1.5小时", "labels": ["学习服务", "高优先级"], "phase": "学习服务"},
    {"title": "[LEARN-004] 实现学习笔记功能", "body": "## 描述\n实现学习笔记的增删改查。\n\n## 验收标准\n- [ ] 实现笔记创建\n- [ ] 实现笔记查询\n- [ ] 实现笔记编辑\n- [ ] 实现笔记删除\n- [ ] 笔记关联课时\n- [ ] 笔记私密设置\n\n## 预估工时\n1.5小时", "labels": ["学习服务", "中优先级"], "phase": "学习服务"},
    {"title": "[LEARN-005] 实现课程问答功能", "body": "## 描述\n实现课程问答和讨论功能。\n\n## 验收标准\n- [ ] 实现提问功能\n- [ ] 实现回答功能\n- [ ] 实现问答列表\n- [ ] 问答搜索功能\n- [ ] 教师回复标识\n- [ ] 问答消息通知\n\n## 预估工时\n1.5小时", "labels": ["学习服务", "中优先级"], "phase": "学习服务"},
    {"title": "[LEARN-006] 实现学习统计", "body": "## 描述\n实现学习数据统计和报表。\n\n## 验收标准\n- [ ] 学习时长统计\n- [ ] 课程完成率统计\n- [ ] 学习活跃度统计\n- [ ] 教师课程统计\n- [ ] 统计报表导出\n\n## 预估工时\n1.5小时", "labels": ["学习服务", "中优先级"], "phase": "学习服务"},
    {"title": "[LEARN-007] 实现证书功能", "body": "## 描述\n实现课程结业证书生成。\n\n## 验收标准\n- [ ] 设计证书模板\n- [ ] 实现证书生成\n- [ ] 实现证书查询\n- [ ] 证书下载功能\n- [ ] 证书验证功能\n\n## 预估工时\n1.5小时", "labels": ["学习服务", "低优先级"], "phase": "学习服务"},
    {"title": "[LEARN-008] 实现作业系统", "body": "## 描述\n实现课程作业发布和提交。\n\n## 验收标准\n- [ ] 实现作业发布\n- [ ] 实现作业提交\n- [ ] 实现作业批改\n- [ ] 作业成绩查询\n- [ ] 作业截止提醒\n\n## 预估工时\n2小时", "labels": ["学习服务", "低优先级"], "phase": "学习服务"},
    {"title": "[LEARN-009] 实现考试系统", "body": "## 描述\n实现在线考试功能。\n\n## 验收标准\n- [ ] 实现试卷创建\n- [ ] 实现在线考试\n- [ ] 实现自动评分\n- [ ] 实现成绩查询\n- [ ] 防作弊机制\n\n## 预估工时\n2小时", "labels": ["学习服务", "低优先级"], "phase": "学习服务"},
    {"title": "[LEARN-010] 实现学习路径", "body": "## 描述\n实现学习路径规划和推荐。\n\n## 验收标准\n- [ ] 设计学习路径\n- [ ] 路径课程关联\n- [ ] 学习路径推荐\n- [ ] 路径进度跟踪\n- [ ] 路径完成证书\n\n## 预估工时\n1.5小时", "labels": ["学习服务", "低优先级"], "phase": "学习服务"},
    
    # ========== 营销服务阶段 (10个) ==========
    {"title": "[MARKET-001] 实现Banner管理", "body": "## 描述\n实现首页Banner的CRUD和展示。\n\n## 验收标准\n- [ ] 设计Banner表\n- [ ] 实现Banner CRUD\n- [ ] 实现Banner排序\n- [ ] Banner缓存Redis\n- [ ] 展示位置管理\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "中优先级"], "phase": "营销服务"},
    {"title": "[MARKET-002] 实现公告管理", "body": "## 描述\n实现系统公告的发布和管理。\n\n## 验收标准\n- [ ] 设计公告表\n- [ ] 实现公告CRUD\n- [ ] 公告置顶功能\n- [ ] 公告阅读统计\n- [ ] 公告消息推送\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "中优先级"], "phase": "营销服务"},
    {"title": "[MARKET-003] 实现短信服务", "body": "## 描述\n集成短信服务商，实现短信发送。\n\n## 验收标准\n- [ ] 集成阿里云短信\n- [ ] 实现验证码发送\n- [ ] 短信发送记录\n- [ ] 短信模板管理\n- [ ] 发送频率限制\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "高优先级"], "phase": "营销服务"},
    {"title": "[MARKET-004] 实现邮件服务", "body": "## 描述\n集成邮件服务，实现邮件发送。\n\n## 验收标准\n- [ ] 配置邮件服务器\n- [ ] 实现邮件发送工具\n- [ ] 邮件模板管理\n- [ ] 邮件发送记录\n- [ ] 批量邮件发送\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "中优先级"], "phase": "营销服务"},
    {"title": "[MARKET-005] 实现积分系统", "body": "## 描述\n实现用户积分获取和消费。\n\n## 验收标准\n- [ ] 设计积分表\n- [ ] 实现积分获取规则\n- [ ] 实现积分消费\n- [ ] 积分明细查询\n- [ ] 积分过期处理\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "低优先级"], "phase": "营销服务"},
    {"title": "[MARKET-006] 实现邀请返利", "body": "## 描述\n实现用户邀请和返利功能。\n\n## 验收标准\n- [ ] 实现邀请码生成\n- [ ] 实现邀请关系绑定\n- [ ] 实现返利计算\n- [ ] 返利记录查询\n- [ ] 邀请统计报表\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "低优先级"], "phase": "营销服务"},
    {"title": "[MARKET-007] 实现活动管理", "body": "## 描述\n实现运营活动的创建和管理。\n\n## 验收标准\n- [ ] 设计活动表\n- [ ] 实现活动CRUD\n- [ ] 活动时间控制\n- [ ] 活动参与统计\n- [ ] 活动效果分析\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "低优先级"], "phase": "营销服务"},
    {"title": "[MARKET-008] 实现SEO优化", "body": "## 描述\n实现基础SEO功能。\n\n## 验收标准\n- [ ] 实现Sitemap生成\n- [ ] 实现robots.txt\n- [ ] 页面Meta管理\n- [ ] 结构化数据\n- [ ] URL优化\n\n## 预估工时\n1小时", "labels": ["营销服务", "低优先级"], "phase": "营销服务"},
    {"title": "[MARKET-009] 实现分享功能", "body": "## 描述\n实现课程分享和追踪。\n\n## 验收标准\n- [ ] 实现分享链接生成\n- [ ] 分享点击统计\n- [ ] 分享海报生成\n- [ ] 分享返利追踪\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "低优先级"], "phase": "营销服务"},
    {"title": "[MARKET-010] 实现数据统计", "body": "## 描述\n实现运营数据统计报表。\n\n## 验收标准\n- [ ] 用户增长统计\n- [ ] 订单转化统计\n- [ ] 课程销售统计\n- [ ] 收入报表统计\n- [ ] 数据可视化展示\n\n## 预估工时\n1.5小时", "labels": ["营销服务", "中优先级"], "phase": "营销服务"},
    
    # ========== 部署上线阶段 (10个) ==========
    {"title": "[DEPLOY-001] 编写Dockerfile", "body": "## 描述\n为各服务编写Dockerfile。\n\n## 验收标准\n- [ ] 编写tjxt-api Dockerfile\n- [ ] 编写tjxt-user Dockerfile\n- [ ] 编写tjxt-course Dockerfile\n- [ ] 编写tjxt-order Dockerfile\n- [ ] 编写tjxt-learn Dockerfile\n- [ ] 多阶段构建优化\n\n## 预估工时\n1.5小时", "labels": ["部署上线", "高优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-002] 编写K8s部署文件", "body": "## 描述\n编写Kubernetes部署YAML文件。\n\n## 验收标准\n- [ ] 编写Deployment YAML\n- [ ] 编写Service YAML\n- [ ] 编写ConfigMap YAML\n- [ ] 编写Secret YAML\n- [ ] 编写Ingress YAML\n- [ ] 编写HPA配置\n\n## 预估工时\n2小时", "labels": ["部署上线", "高优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-003] 配置CI/CD流水线", "body": "## 描述\n配置Jenkins/GitLab CI自动化部署。\n\n## 验收标准\n- [ ] 配置代码仓库\n- [ ] 编写Jenkinsfile\n- [ ] 配置自动化构建\n- [ ] 配置自动化测试\n- [ ] 配置自动化部署\n- [ ] 配置回滚机制\n\n## 预估工时\n2小时", "labels": ["部署上线", "高优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-004] 配置Nginx负载均衡", "body": "## 描述\n配置Nginx作为反向代理和负载均衡。\n\n## 验收标准\n- [ ] 配置upstream\n- [ ] 配置反向代理\n- [ ] 配置负载均衡策略\n- [ ] 配置SSL证书\n- [ ] 配置静态资源缓存\n\n## 预估工时\n1.5小时", "labels": ["部署上线", "高优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-005] 配置域名和HTTPS", "body": "## 描述\n配置域名解析和SSL证书。\n\n## 验收标准\n- [ ] 购买/配置域名\n- [ ] 配置DNS解析\n- [ ] 申请SSL证书\n- [ ] 配置HTTPS\n- [ ] 配置HTTP跳转HTTPS\n\n## 预估工时\n1小时", "labels": ["部署上线", "高优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-006] 配置日志收集", "body": "## 描述\n配置ELK或Loki日志收集系统。\n\n## 验收标准\n- [ ] 部署日志收集Agent\n- [ ] 配置日志格式\n- [ ] 配置日志收集规则\n- [ ] 配置日志存储\n- [ ] 配置日志查询\n\n## 预估工时\n1.5小时", "labels": ["部署上线", "中优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-007] 配置监控告警", "body": "## 描述\n配置Prometheus+Grafana监控告警。\n\n## 验收标准\n- [ ] 部署Prometheus\n- [ ] 配置服务监控\n- [ ] 部署Grafana\n- [ ] 配置监控大盘\n- [ ] 配置告警规则\n\n## 预估工时\n1.5小时", "labels": ["部署上线", "中优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-008] 编写部署文档", "body": "## 描述\n编写详细的部署操作文档。\n\n## 验收标准\n- [ ] 环境准备文档\n- [ ] 服务部署文档\n- [ ] 配置说明文档\n- [ ] 故障排查文档\n- [ ] 运维手册\n\n## 预估工时\n1.5小时", "labels": ["部署上线", "中优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-009] 性能压测", "body": "## 描述\n使用JMeter进行性能压测。\n\n## 验收标准\n- [ ] 编写压测脚本\n- [ ] 配置压测环境\n- [ ] 执行压测\n- [ ] 分析压测结果\n- [ ] 性能优化\n\n## 预估工时\n1.5小时", "labels": ["部署上线", "中优先级"], "phase": "部署上线"},
    {"title": "[DEPLOY-010] 上线 checklist", "body": "## 描述\n完成上线前的最终检查。\n\n## 验收标准\n- [ ] 功能完整性检查\n- [ ] 安全性检查\n- [ ] 性能检查\n- [ ] 备份策略检查\n- [ ] 回滚方案准备\n\n## 预估工时\n1小时", "labels": ["部署上线", "高优先级"], "phase": "部署上线"},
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
        issue_number = response.json().get("number")
        print(f"✅ 创建成功: {title} (#{issue_number})")
        return issue_number
    else:
        print(f"❌ 创建失败: {title} - {response.status_code}")
        print(f"   错误: {response.text}")
        return None

def main():
    if not GITHUB_TOKEN:
        print("❌ 错误: 请设置 GITHUB_TOKEN 环境变量")
        print("获取方法: https://github.com/settings/tokens")
        return
    
    print(f"🚀 开始创建剩余 Issues 到 {REPO_OWNER}/{REPO_NAME}")
    print(f"📊 总共 {len(STORIES)} 个 Story\n")
    
    success_count = 0
    created_issues = []
    
    for i, story in enumerate(STORIES, 1):
        print(f"[{i}/{len(STORIES)}] ", end="")
        issue_number = create_issue(story["title"], story["body"], story["labels"])
        if issue_number:
            success_count += 1
            created_issues.append({
                "number": issue_number,
                "title": story["title"],
                "phase": story["phase"]
            })
        time.sleep(1)  # 避免触发速率限制
    
    print(f"\n✅ 完成! 成功创建 {success_count}/{len(STORIES)} 个 Issues")
    
    # 保存创建的 issues 列表，用于后续添加到 project
    with open("created_issues_remaining.json", "w", encoding="utf-8") as f:
        json.dump(created_issues, f, ensure_ascii=False, indent=2)
    
    print(f"\n📋 Issues 列表已保存到 created_issues_remaining.json")
    print(f"\n接下来运行: python3 add_remaining_to_project.py")

if __name__ == "__main__":
    main()
