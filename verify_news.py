import requests

def test_news():
    symbol = "AAPL"
    url = f"https://query1.finance.yahoo.com/v1/finance/search?q={symbol}"
    headers = {'User-Agent': 'ADK Agent'}
    try:
        response = requests.get(url, headers=headers)
        print(f"Status Code: {response.status_code}")
        news = response.json().get('news', [])
        print(f"Found {len(news)} news items")
        for item in news[:3]:
            print(f"- {item.get('title')}")
            print(f"  {item.get('link')}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_news()
