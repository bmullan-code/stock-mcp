# server.py
from typing import Optional
from fastmcp import FastMCP
from fastmcp.server.dependencies import get_http_request
from fastmcp.server.dependencies import get_http_headers
from fastmcp.server.context import Context
import json
import requests

def create_app():
    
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