import re
from datetime import datetime, timedelta

def parse_message(text: str) -> dict:
    text = text.lower()

    # Valor
    amount = None
    m = re.search(r'(\d+[.,]?\d*)', text)
    if m:
        amount = float(m.group(1).replace(',', '.'))

    # Tipo
    trans_type = "income" if any(w in text for w in ["recebi", "ganhei", "salário", "salario", "venda"]) else "expense"

    # Método
    if "cartão" in text and "crédito" in text:
        payment_method = "Cartão de Crédito"
    elif "cartão" in text:
        payment_method = "Cartão de Débito"
    elif "pix" in text:
        payment_method = "Pix"
    elif "dinheiro" in text:
        payment_method = "Dinheiro"
    else:
        payment_method = "Não informado"

    # Data
    if "hoje" in text:
        date = datetime.now().date()
    elif "ontem" in text:
        date = (datetime.now() - timedelta(days=1)).date()
    else:
        date = datetime.now().date()

    # Nome/descrição
    name = re.sub(r'\d+[.,]?\d*', '', text)
    for w in ["gastei", "recebi", "no", "na", "em", "com", "pix", "dinheiro",
              "cartão", "cartao", "crédito", "credito", "débito", "debito",
              "hoje", "ontem"]:
        name = name.replace(w, "")
    name = name.strip().title()

    return {
        "amount": amount,
        "type": trans_type,
        "name": name if name else "Não informado",
        "payment_method": payment_method,
        "date": str(date),
    }
