import asyncio
from fastmcp import Client, FastMCP
import os



token = os.getenv("token")
url = f"{os.getenv("url")}/mcp"

# print(token,url)

client = Client(url,auth=token)

async def main():
    async with client:
        # Basic server interaction
        await client.ping()
        
        # List available operations
        tools = await client.list_tools()
        resources = await client.list_resources()
        prompts = await client.list_prompts()
        
        # Execute operations
        result = await client.call_tool("get_stock_price", {"symbol":"GOOG"})
        print(result)

asyncio.run(main())