# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

这是一个 MCP (Model Context Protocol) 服务器，用于课程表系统的认证服务。

## Commands

```bash
# 激活虚拟环境并运行 MCP 服务器
source .venv/Scripts/activate  # Linux/Mac
.venv\Scripts\activate         # Windows
python mcp_login_server.py
```

## Architecture

项目结构非常简单：
- **入口文件**: `mcp_login_server.py` - 包含所有 MCP 工具定义
- **依赖**: 使用 FastMCP 框架，提供 `login_to_system` 和 `get_saved_token` 两个工具

### 技术栈
- Python 3.14.3
- FastMCP (MCP 服务器框架)
- httpx (异步 HTTP 客户端)
- redis (Redis 客户端)

### 核心功能
1. `login_to_system(user_type, user_name, password)` - 用户登录验证，Token 存入 Redis
2. `get_saved_token()` - 查看 Redis 中存储的 Token

### 配置
- 后端 API: `http://localhost:8080/v1/auth`
- Redis: `localhost:6379`
- Token Key: `auth:token:mcp` (有效期 2 小时)