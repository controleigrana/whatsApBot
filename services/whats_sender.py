import os
import httpx
from dotenv import load_dotenv

load_dotenv()

ZAPI_API_BASE = os.getenv("ZAPI_API_BASE", "https://api.z-api.io").rstrip("/")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID", "")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN", "")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN", "")

async def send_text(phone: str, message: str):
    if not (ZAPI_INSTANCE_ID and ZAPI_TOKEN and ZAPI_CLIENT_TOKEN):
        raise RuntimeError("Defina ZAPI_INSTANCE_ID, ZAPI_TOKEN e ZAPI_CLIENT_TOKEN no .env")

    url = f"{ZAPI_API_BASE}/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"
    payload = {"phone": phone, "message": message}

    # mande as duas formas do header por segurança
    headers = {
        "Client-Token": ZAPI_CLIENT_TOKEN,
        "client-token": ZAPI_CLIENT_TOKEN,
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.post(url, json=payload, headers=headers)
        if r.status_code >= 400:
            try:
                print("ZAPI ERROR", r.status_code, r.json())
            except Exception:
                print("ZAPI ERROR", r.status_code, r.text)
            r.raise_for_status()
        return r.json()
