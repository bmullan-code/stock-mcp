import asyncio
from fastmcp import Client
import os
import sys

async def main():
    url_env = os.getenv("url")
    if not url_env:
        print("Error: 'url' environment variable not set.")
        sys.exit(1)
        
    url = f"{url_env}/mcp"
    token = os.getenv("token")
    
    print(f"Connecting to: {url}")
    client = Client(url) if not token else Client(url, auth=token)

    async with client:
        # Basic server interaction
        print("Pinging server...")
        await client.ping()
        
        # List available operations
        print("Listing operations...")
        tools = await client.list_tools()
        print(f"Available tools: {[t.name for t in tools]}")
        
        # Execute operations
        symbol = "GOOG"
        print(f"Calling get_stock_price for {symbol}...")
        try:
            result = await client.call_tool("get_stock_price", {"symbol": symbol})
            print("\nResult:")
            print(result)
        except Exception as e:
            print(f"Error calling tool: {e}")

if __name__ == "__main__":
    asyncio.run(main())