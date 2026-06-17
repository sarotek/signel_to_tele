import os
import hmac
import hashlib
from fastapi import FastAPI, Request, HTTPException, Header
from dotenv import load_dotenv
from telegram_notifier import send_signal

load_dotenv()

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "")
app = FastAPI(title="TradingView Signal Bot")


def verify_secret(token: str | None) -> bool:
    if not WEBHOOK_SECRET:
        return True
    if not token:
        return False
    return hmac.compare_digest(token, WEBHOOK_SECRET)


@app.get("/")
async def health():
    return {"status": "ok", "service": "TradingView Signal Bot"}


@app.post("/webhook")
async def webhook(request: Request, x_secret: str | None = Header(default=None)):
    if not verify_secret(x_secret):
        raise HTTPException(status_code=401, detail="Unauthorized")

    try:
        data = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    required = ["action", "symbol", "price"]
    for field in required:
        if field not in data:
            raise HTTPException(status_code=400, detail=f"Missing field: {field}")

    await send_signal(data)
    return {"status": "sent", "signal": data}
