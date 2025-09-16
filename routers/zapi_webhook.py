from fastapi import APIRouter, Request, HTTPException
from services.parser import parse_message
from services.transactions_repo import insert_transaction
from services.whats_sender import send_text

router = APIRouter()

@router.post("/whats/zapi")
async def zapi_webhook(request: Request):
    body = await request.json()

    # Ignore grupos e mensagens enviadas por você mesmo
    if body.get("isGroup"):
        return {"status": "ignored", "reason": "group"}
    if body.get("fromMe"):
        return {"status": "ignored", "reason": "fromMe"}

    # Pega o telefone do remetente (chat 1:1)
    phone = str(body.get("phone") or body.get("from") or body.get("chatId") or body.get("remoteJid") or "").strip()
    phone = phone.replace("@c.us", "")

    # Texto mesmo (não áudio/reação/etc.)
    text = str(body.get("message") or body.get("text") or body.get("body") or body.get("content") or "").strip()
    if not text:
        return {"status": "ignored", "reason": "non-text"}

    dados = parse_message(text)

    # Se não encontrou valor, não grava para não sujar a tabela
    if dados["amount"] is None:
        try:
            await send_text(phone, "Não entendi o valor. Ex: gastei 25 no mercado.")
        except Exception as e:
            print("Falha ao responder (no-amount):", e)
        return {"status": "ok", "handled": "no-amount"}

    created = await insert_transaction(dados)

    resumo = f"Anotei: R$ {dados['amount']:.2f} • {dados['name']} • {dados['payment_method']} • {dados['date']}"
    try:
        await send_text(phone, "✅ " + resumo)
    except Exception as e:
        print("Falha ao responder (ok):", e, "destino:", phone)

    return {"status": "ok", "created": created}
