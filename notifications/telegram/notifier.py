"""
Telegram Notification Service
"""
import os
import time
from loguru import logger

try:
    from telegram import Bot
except ImportError:
    Bot = None


class TelegramNotifier:
    def __init__(self, bot_token: str = None, chat_id: str = None):
        self.bot_token = bot_token or os.getenv("TELEGRAM_BOT_TOKEN")
        self.chat_id = chat_id or os.getenv("TELEGRAM_CHAT_ID")
        
        if Bot and self.bot_token:
            self.bot = Bot(token=self.bot_token)
        else:
            self.bot = None
    
    def send_message(self, message: str) -> bool:
        """發送訊息"""
        if not self.bot:
            logger.warning("Telegram not configured")
            return False
        
        try:
            self.bot.send_message(chat_id=self.chat_id, text=message, parse_mode="Markdown")
            return True
        except Exception as e:
            logger.error(f"Failed to send: {e}")
            return False
    
    def send_signal(self, market: str, probability: float, signal: str):
        """發送信號"""
        emoji = "🟢" if signal == "buy_yes" else "🔴" if signal == "buy_no" else "⚪"
        msg = f"{emoji} *交易信號*\n\n🏟️ *{market}*\n📊 *{probability:.1%}*\n🎯 *{signal}*"
        return self.send_message(msg)
