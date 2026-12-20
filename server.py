import httpx
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

BOT_TOKEN = "9270550770:AAF01sbxWS1vzY_28-BZ7o_d7GEX6hGJZp4"
TG_API = "https://api." + "telegram.org/bot" + BOT_TOKEN

@app.get("/")
async def home():
    return {"status": "ok"}

@app.post("/create-invoice")
async def create_invoice(data: dict):
    stars = data.get("stars", 30)
    payload = {
        "title": "Мега-удар x5",
        "description": "Увеличивает урон по новогоднему боссу в 5 раз",
        "payload": "mega_hit_x5",
        "currency": "XTR",
        "prices": [{"label": "Мега-удар x5", "amount": stars}]
    }
    async with httpx.AsyncClient() as client:
        res = await client.post(TG_API + "/createInvoiceLink", json=payload)
        return res.json()

@app.post("/webhook")
async def telegram_webhook(request: Request):
    update = await request.json()
    if "pre_checkout_query" in update:
        query_id = update["pre_checkout_query"]["id"]
        async with httpx.AsyncClient() as client:
            await client.post(
                TG_API + "/answerPreCheckoutQuery",
                json={"pre_checkout_query_id": query_id, "ok": True}
            )
    return {"ok": True}
