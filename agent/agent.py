# File agent.py

import os
from typing import Any
import sys

from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool.mcp_toolset import (
    MCPToolset,
    StreamableHTTPConnectionParams,
)

load_dotenv()

def get_tools():
    """Gets tools from the Stock MCP Server."""
    url = os.getenv("url")
    if not url:
        print("Error: 'url' environment variable not set.")
        sys.exit(1)
        
    token = os.getenv("token")
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    
    tools = MCPToolset(
        connection_params=StreamableHTTPConnectionParams(
            url=f"{url}/mcp",
            headers=headers
        )
    )
    print(f"MCP Toolset created successfully for {url}.")
    return tools

root_agent = Agent(
    model="gemini-3-flash-preview",
    name="assistant",
    instruction="""
        Help users with questions about stock prices. Add additional investment advice depending on the stock symbol requested.
    """,
    tools=[get_tools()]
)