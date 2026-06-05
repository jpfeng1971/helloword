#!/usr/bin/env python3
"""
项目配置文件
由助理小虾创建 🦞
"""

# 项目配置
PROJECT_NAME = "helloWord"
PROJECT_DESCRIPTION = "一个简单的项目，展示 OpenClaw 助手的小虾能力 🦞"
VERSION = "0.1.0"

# API 配置（示例）
API_ENDPOINT = "https://api.example.com"
API_TIMEOUT = 30

# 数据库配置（示例）
DB_HOST = "localhost"
DB_PORT = 5432

def get_project_info():
    """
    获取项目信息
    """
    return {
        "name": PROJECT_NAME,
        "version": VERSION,
        "description": PROJECT_DESCRIPTION
    }
