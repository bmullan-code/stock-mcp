# server.py
import logging
import httpx
from fastmcp import FastMCP

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("stock-mcp")

def create_app():
    
    mcp = FastMCP("stock-mcp")

    @mcp.tool
    async def get_stock_price(symbol: str) -> float:
        """Fetches the current stock price for a given ticker symbol."""
        logger.info(f"Fetching stock price for symbol: {symbol}")
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
        headers = {'User-Agent': 'ADK Agent'}
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, headers=headers)
                response.raise_for_status()
                data = response.json()
                
                if 'chart' not in data or not data['chart']['result']:
                    logger.error(f"Symbol not found: {symbol}")
                    raise ValueError(f"Could not find data for symbol: {symbol}")
                    
                price = data['chart']['result'][0]['meta']['regularMarketPrice']
                logger.info(f"Successfully fetched price for {symbol}: {price}")
                return price
            except httpx.HTTPStatusError as e:
                logger.error(f"HTTP error fetching price for {symbol}: {e}")
                raise Exception(f"Failed to fetch stock price for {symbol}: {e.response.status_code}")
            except (KeyError, IndexError, TypeError) as e:
                logger.error(f"Data format error for {symbol}: {e}")
                raise Exception(f"Unexpected data format from price source for {symbol}")
            except Exception as e:
                logger.error(f"Unexpected error for {symbol}: {e}")
                raise
    
    @mcp.tool
    async def get_stock_news(symbol: str) -> str:
        """Fetches the latest news headlines and links for a given ticker symbol."""
        logger.info(f"Fetching news for symbol: {symbol}")
        url = f"https://query1.finance.yahoo.com/v1/finance/search?q={symbol}"
        headers = {'User-Agent': 'ADK Agent'}
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, headers=headers)
                response.raise_for_status()
                data = response.json()
                news_items = data.get('news', [])
                
                if not news_items:
                    logger.info(f"No news found for {symbol}")
                    return f"No news found for {symbol}."
                
                result = []
                for item in news_items:
                    title = item.get('title')
                    link = item.get('link')
                    if title and link:
                        result.append(f"- {title}\n  {link}")
                
                logger.info(f"Successfully fetched {len(result)} news items for {symbol}")
                return "\n\n".join(result)
            except httpx.HTTPStatusError as e:
                logger.error(f"HTTP error fetching news for {symbol}: {e}")
                return f"Failed to fetch stock news for {symbol}: {e.response.status_code}"
            except Exception as e:
                logger.error(f"Unexpected error fetching news for {symbol}: {e}")
                return f"An error occurred while fetching news for {symbol}"
    
    return mcp.http_app()

app = create_app()  # Uvicorn will use this