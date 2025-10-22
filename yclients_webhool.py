from fastapi import FastAPI, Request
import json
from datetime import datetime

app = FastAPI()

# В памяти будем хранить последние 100 уведомлений
webhook_logs = []

@app.post("/yclients/callback")
async def yclients_callback(request: Request):
    data = await request.json()
    webhook_logs.append({
        "time": datetime.utcnow().isoformat(),
        "data": data
    })
    # ограничиваем количество хранимых логов
    if len(webhook_logs) > 100:
        webhook_logs.pop(0)
    print("📩 Webhook received:", data)
    return {"status": "ok"}

@app.get("/yclients/logs")
async def get_logs():
    return {"count": len(webhook_logs), "logs": webhook_logs}
