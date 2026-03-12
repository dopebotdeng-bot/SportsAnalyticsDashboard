"""
Kalshi Data Collector
"""
import os
import requests
from loguru import logger

class KalshiCollector:
    BASE_URL = "https://api.kalshi.com/trade-api/v2"
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("KALSHI_API_KEY")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
    
    def get_markets(self, limit: int = 50):
        """取得市場列表"""
        try:
            response = self.session.get(f"{self.BASE_URL}/markets", params={"limit": limit})
            response.raise_for_status()
            data = response.json()
            return data.get("markets", [])
        except Exception as e:
            logger.error(f"Failed to fetch markets: {e}")
            return []
    
    def get_market(self, market_id: str):
        """取得市場詳情"""
        try:
            response = self.session.get(f"{self.BASE_URL}/markets/{market_id}")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Failed to fetch market: {e}")
            return None
