from pydantic import BaseModel
from typing import Optional

class TransactionIn(BaseModel):
    user_id: str
    name: str
    type: str              # "income" | "expense"
    category: str
    amount: float
    date: str              # "YYYY-MM-DD"
    payment_method: str
    bank_id: Optional[str] = None
    card_id: Optional[str] = None
    installments: Optional[int] = None
