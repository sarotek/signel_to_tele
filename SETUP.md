# TradingView → Telegram Signal Bot

## ขั้นตอนการตั้งค่า

### 1. ติดตั้ง Python dependencies
```bash
cd claude+tradingview
pip install -r requirements.txt
```

### 2. ตั้งค่า .env
```bash
cp .env.example .env
```
แก้ไขไฟล์ `.env`:
```
TELEGRAM_BOT_TOKEN=  ← Token จาก @BotFather
TELEGRAM_CHAT_ID=    ← Chat ID (ส่งข้อความให้ @userinfobot เพื่อดู ID)
WEBHOOK_SECRET=      ← รหัสลับที่คุณตั้งเอง เช่น "mySecret123"
PORT=8000
```

### 3. รัน Server
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 4. เปิด Port ออก Internet (ถ้าทดสอบบนเครื่องตัวเอง)
ใช้ [ngrok](https://ngrok.com):
```bash
ngrok http 8000
```
จะได้ URL เช่น `https://abc123.ngrok.io`

### 5. ตั้งค่า Pine Script ใน TradingView
1. เปิด TradingView → Pine Script Editor
2. วางโค้ดจาก `pine_script/strategy.pine`
3. แก้ไข `webhookURL` เป็น URL ของคุณ เช่น `https://abc123.ngrok.io/webhook`
4. แก้ไข `secret` ให้ตรงกับ `WEBHOOK_SECRET` ใน .env

### 6. ตั้ง Alert ใน TradingView
1. คลิกที่ Strategy → Add Alert
2. Condition: ตั้งตามที่ต้องการ
3. Notifications → Webhook URL: ใส่ `https://your-server.com/webhook`
4. ใส่ Header: `X-Secret: your_secret_key_here`
5. Message: ปล่อยว่าง (Pine Script จัดการเอง)

---

## โครงสร้างข้อมูล Webhook
```json
{
  "action": "BUY",
  "symbol": "BTCUSDT",
  "price": "65432.10",
  "timeframe": "240",
  "rsi": "45.2",
  "strategy": "EMA+RSI+MACD",
  "comment": "optional message"
}
```

## ทดสอบ Manual
```bash
curl -X POST http://localhost:8000/webhook \
  -H "Content-Type: application/json" \
  -H "X-Secret: your_secret_key_here" \
  -d '{"action":"BUY","symbol":"BTCUSDT","price":"65000","timeframe":"4H","strategy":"EMA+RSI+MACD"}'
```
