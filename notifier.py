# ============================================================
#  notifier.py  —  텔레그램 알림 (선택)
#(텔레그램 알림)

# ============================================================
import requests
import config as cfg

def send(message: str):
    if not cfg.TELEGRAM_TOKEN or not cfg.TELEGRAM_CHAT_ID:
        return  # 설정 없으면 스킵
    url = f"https://api.telegram.org/bot{cfg.TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": cfg.TELEGRAM_CHAT_ID, "text": message})
