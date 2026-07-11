import requests
from dotenv import load_dotenv
import os

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID_BOT = os.getenv("TELEGRAM_CHAT_ID_BOT")

url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
payload = {
    "chat_id": TELEGRAM_CHAT_ID_BOT, 
    "text": "Hello, I text you throught another platform"
    }
response = requests.post(url, json=payload)
