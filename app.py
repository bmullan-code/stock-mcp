"""
This module defines a FastMCP server with a tool to fetch stock prices.

The server provides a single tool, `get_stock_price`, which retrieves the current
stock price for a given symbol using the Yahoo Finance API.
"""
# server.py
from typing import Optional
from fastmcp import FastMCP
from fastmcp.server.dependencies import get_http_request
from fastmcp.server.dependencies import get_http_headers
from fastmcp.server.context import Context
import json
import requests

def create_app():
    """
    Creates and configures the FastMCP application.

    This function initializes the FastMCP instance and registers the
    `get_stock_price` tool.

    Returns:
        The configured FastMCP application.
    """
    mcp = FastMCP("stock-mcp")

    @mcp.tool
    def get_stock_price(symbol: str) -> float:
        """Fetches the current stock price for a given ticker symbol."""
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
        headers = {'User-Agent': 'ADK Agent'}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        price = response.json()['chart']['result'][0]['meta']['regularMarketPrice']
        return price
    
    return mcp.http_app()

app = create_app()  # Uvicorn will use this