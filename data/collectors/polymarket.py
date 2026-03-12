"""
Polymarket Data Collector
"""
import os
import requests
from loguru import logger

class PolymarketCollector:
    BASE_URL = "https://clob.polymarket.com"
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("POLYMARKET_API_KEY")
        self.session = requests.Session()
    
    def get_markets(self, limit: int = 50):
        """取得市場列表"""
        try:
            response = self.session.get(f"{self.BASE_URL}/markets", params={"limit": limit})
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Failed to fetch markets: {e}")
            return []
    
    def get_market(self, condition_id: str):
        """取得市場詳情"""
        try:
            response = self.session.get(f"{self.BASE_URL}/markets/{condition_id}")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Failed to fetch market: {e}")
            return None
