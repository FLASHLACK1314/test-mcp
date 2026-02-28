from mcp.server.fastmcp import FastMCP
import httpx
import redis
import json

# 1. 初始化
mcp = FastMCP("Timetable-Auth")
# decode_responses=True 确保读写都是字符串
redis_client = redis.Redis(host='localhost', port=6379, decode_responses=True)

BASE_URL = "http://localhost:8080/v1/auth"
TOKEN_KEY = "auth:token:mcp"

@mcp.tool()
async def login_to_system(user_type: str, user_name: str, password: str) -> str:
    """
    用户登录验证工具。
    成功后提取 token 存入 Redis (Key: auth:token:mcp)。
    """
    payload = {
        "user_type": user_type,
        "user_name": user_name,
        "password": password
    }

    async with httpx.AsyncClient() as client:
        try:
            headers = {"Content-Type": "application/json;charset=UTF-8"}
            response = await client.post(f"{BASE_URL}/login", json=payload, headers=headers)
            
            result = response.json()
            
            if response.status_code == 200 and result.get("code") == 200:
                # --- 核心逻辑：提取 Token ---
                # 根据你提供的结构：result['data']['token']
                data = result.get("data", {})
                token = data.get("token")
                admin_uuid = data.get("system_admin_info", {}).get("admin_uuid")
                
                if token:
                    # 将 Token 存入 Redis，有效期 2 小时
                    redis_client.setex(TOKEN_KEY, 7200, token)
                    
                    return (f"✅ 登录成功！\n"
                            f"🔑 Token 已持久化至 Redis: {TOKEN_KEY}\n"
                            f"👤 管理员UUID: {admin_uuid}\n"
                            f"🌐 欢迎回来，{user_name}！")
                else:
                    return "⚠️ 登录成功但未获取到 Token，请检查后端返回结构。"
            else:
                return f"❌ 登录失败: {result.get('message', '未知错误')}"
                
        except Exception as e:
            return f"⚠️ 接口请求异常: {str(e)}"

@mcp.tool()
async def get_saved_token() -> str:
    """调试工具：查看当前 Redis 中存储的 Token"""
    token = redis_client.get(TOKEN_KEY)
    if token:
        return f"当前 Redis 中的 Token: {token}"
    return "Redis 中没有找到有效 Token，请重新登录。"

if __name__ == "__main__":
    mcp.run()