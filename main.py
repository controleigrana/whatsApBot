from fastapi import FastAPI
from routers import webhook
from routers import zapi_webhook
from routers import meta_webhook  

app = FastAPI(title="Whats Bot - Webhook")

@app.get("/health")
async def health():
    return {"ok": True}

app.include_router(webhook.router)
app.include_router(zapi_webhook.router)
app.include_router(meta_webhook.router)