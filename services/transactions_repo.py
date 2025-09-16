import os
from dotenv import load_dotenv
from models.transaction import TransactionIn
from services.supabase_client import sb_insert

load_dotenv()

async def insert_transaction(parsed: dict):
    user_id = os.getenv("TEST_USER_ID")
    if not user_id:
        raise RuntimeError("TEST_USER_ID não definido no .env")

    if parsed.get("amount") is None:
        raise ValueError("amount ausente")

    payload = TransactionIn(
        user_id=user_id,
        name=parsed["name"],
        type=parsed["type"],
        category=parsed["name"],
        amount=float(parsed["amount"]),
        date=parsed["date"],
        payment_method=parsed["payment_method"]
    ).model_dump()

    return await sb_insert("transactions", payload)
