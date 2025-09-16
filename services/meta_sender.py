import os
import httpx
from dotenv import load_dotenv

load_dotenv()

class MetaSender:
    """
    Cliente mínimo para enviar mensagens de texto pela WhatsApp Cloud API (Meta).
    OBS: o token do modo 'Getting Started' expira ~24h.
    """
    def __init__(self) -> None:
        self.phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID", "").strip()
        self.token = os.getenv("WHATSAPP_TOKEN", "").strip()  # ⚠ expira ~24h em sandbox
        if not self.phone_number_id or not self.token:
            raise RuntimeError("Defina WHATSAPP_PHONE_NUMBER_ID e WHATSAPP_TOKEN no .env")

        self.base_url = f"https://graph.facebook.com/v20.0/{self.phone_number_id}/messages"
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }

    async def send_text(self, to_e164: str, body: str) -> dict:
        """
        Envia texto.
        :param to_e164: E.164 SEM '+', ex.: '5511999998888'
        """
        payload = {
            "messaging_product": "whatsapp",
            "to": to_e164,
            "type": "text",
            "text": {"body": body}
        }
        async with httpx.AsyncClient(timeout=20) as client:
            resp = await client.post(self.base_url, headers=self.headers, json=payload)
            if resp.status_code >= 400:
                try:
                    print("META ERROR", resp.status_code, resp.json())
                except Exception:
                    print("META ERROR", resp.status_code, resp.text)
                resp.raise_for_status()
            return resp.json()
