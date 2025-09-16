from fastapi import APIRouter, Request, HTTPException
import os
from services.parser import parse_message
from services.transactions_repo import insert_transaction
from services.meta_sender import MetaSender

router = APIRouter()
VERIFY_TOKEN = os.getenv("META_VERIFY_TOKEN", "dev-verify")

# instância do sender (reusa conexão httpx internamente)
_meta = MetaSender()

# GET: verificação (Configure Webhook → Verify & Save)
@router.get("/whats/meta/webhook")
async def meta_verify(mode: str | None = None,
                      hub_challenge: str | None = None,
                      hub_verify_token: str | None = None):
    if mode == "subscribe" and hub_verify_token == VERIFY_TOKEN:
        try:
            return int(hub_challenge or 0)
        except Exception:
            return hub_challenge or ""
    raise HTTPException(status_code=403, detail="Verification failed")

# POST: mensagens recebidas
@router.post("/whats/meta/webhook")
async def meta_receive(request: Request):
    body = await request.json()
    try:
        # estrutura: entry -> changes -> value -> messages[]
        for entry in body.get("entry", []):
            for change in entry.get("changes", []):
                value = change.get("value", {})
                messages = value.get("messages", [])
                contacts = value.get("contacts", [])
                if not messages:
                    continue

                msg = messages[0]
                wa_id = contacts[0]["wa_id"] if contacts else msg.get("from", "")  # ex.: '55119...'
                msg_type = msg.get("type")

                # ignorar não-texto neste MVP
                if msg_type != "text":
                    continue

                text = (msg.get("text", {}) or {}).get("body", "").strip()
                if not text:
                    continue

                dados = parse_message(text)

                # se não há valor, não grava; responde instrução
                if dados.get("amount") is None:
                    try:
                        await _meta.send_text(wa_id, "Não entendi o valor. Ex: gastei 25 no mercado.")
                    except Exception as e:
                        print("Falha ao responder (no-amount):", e)
                    continue

                # grava no Supabase
                try:
                    await insert_transaction(dados)
                except Exception as e:
                    print("Falha ao inserir transação:", e)
                    continue

                resumo = f"Anotei: R$ {dados['amount']:.2f} • {dados['name']} • {dados['payment_method']} • {dados['date']}"
                try:
                    await _meta.send_text(wa_id, "✅ " + resumo)
                except Exception as e:
                    print("Falha ao responder (ok):", e)

    except Exception as e:
        print("META WEBHOOK ERROR:", e, "BODY:", body)

    return {"status": "ok"}
