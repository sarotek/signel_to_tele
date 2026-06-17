import httpx
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

EMOJI = {
    "BUY": "🟢",
    "SELL": "🔴",
    "CLOSE": "⚪️",
}


async def send_signal(signal: dict):
    action = signal.get("action", "").upper()
    emoji = EMOJI.get(action, "🔔")

    lines = [
        f"{emoji} <b>{action} Signal</b>",
        f"📊 Symbol: <b>{signal.get('symbol', 'N/A')}</b>",
        f"💰 Price: <b>{signal.get('price', 'N/A')}</b>",
        f"⏱ Timeframe: {signal.get('timeframe', 'N/A')}",
        f"📈 Strategy: {signal.get('strategy', 'EMA+RSI+MACD')}",
    ]

    if signal.get("rsi"):
        lines.append(f"RSI: {signal['rsi']}")
    if signal.get("comment"):
        lines.append(f"💬 {signal['comment']}")

    text = "\n".join(lines)

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{TELEGRAM_API}/sendMessage",
            json={
                "chat_id": CHAT_ID,
                "text": text,
                "parse_mode": "HTML",
            },
            timeout=10,
        )
        resp.raise_for_status()
        return resp.json()
