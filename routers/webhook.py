from fastapi import APIRouter
from models.webhook import WebhookIn
from services.parser import parse_message
from services.transactions_repo import insert_transaction

router = APIRouter()

@router.post("/webhook")
async def receber_mensagem(payload: WebhookIn):
    mensagem = payload.mensagem
    dados = parse_message(mensagem)

    if dados["amount"] is None:
        return {"status": "erro", "mensagem": "Não encontrei um valor na mensagem."}

    created = await insert_transaction(dados)
    return {"status": "ok", "dados": dados, "created": created}
