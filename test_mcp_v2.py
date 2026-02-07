import requests
import json
import time

url = "http://localhost:8000/mcp"
headers = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream"
}

# 1. Initialize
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
resp = requests.post(url, json=init_payload, headers=headers, stream=True)
print(f"Init Status: {resp.status_code}")

# The session ID is in the server logs. We can't easily get it from the stream here 
# without parsing it, but let's see if it's in a header or cookie.
print(f"Headers: {resp.headers}")

# In FastMCP over HTTP, often the session ID is managed via cookies if not query params.
# Let's try to find it in the server logs again but more reliably.
