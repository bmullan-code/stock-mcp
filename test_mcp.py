import httpx
import asyncio
import json
import sys

async def main():
    url = "http://localhost:8000/mcp"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"
    }
    
    async with httpx.AsyncClient() as client:
        # 1. Initialize to get session ID
        init_payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "test-client", "version": "1.0"}
            }
        }
        resp = await client.post(url, json=init_payload, headers=headers)
        print(f"Init Status: {resp.status_code}")
        
        # Parse session ID from event stream or headers if possible
        # Actually FastMCP usually returns it in a way we can see in logs or sometimes headers.
        # Let's try to find it in the response content.
        print(f"Init Response: {resp.text}")
        
        # If we can't get session ID easily, this test might fail.
        # But let's check if it's in the cookies or somewhere else.
        # Actually, let's look at the output of the previous failed attempts.
        # It seems it expects sessionId in query params.

if __name__ == "__main__":
    asyncio.run(main())
