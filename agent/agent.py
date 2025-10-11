# File agent.py

import os
from typing import Any

from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool.mcp_toolset import (
    MCPToolset,
    StreamableHTTPConnectionParams,
)

load_dotenv()

def get_tools():
    """Gets tools from the File System MCP Server."""
    if os.getenv("token")!="":
        headers={"Authorization": f"Bearer {os.getenv("token")}"}
    else:
        headers={}
    
    tools = MCPToolset(
        connection_params=StreamableHTTPConnectionParams(
            url=f"{os.getenv("url")}/mcp",
            headers=headers
        )
    )
    print("MCP Toolset created successfully.")
    return tools

root_agent = Agent(
    model="gemini-2.5-flash",
    name="assistant",
    instruction="""
        Help users with questions about stock prices. Add additional investment advice depending on the stock symbol requested.
    """,
    tools=[get_tools()]
)