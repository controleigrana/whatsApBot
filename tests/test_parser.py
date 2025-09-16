import pytest
from services.parser import parse_message

@pytest.mark.parametrize("msg,amount,type_", [
    ("gastei 45 no mercado com cartão hoje", 45.0, "expense"),
    ("recebi 1200 salario", 1200.0, "income"),
])
def test_parse_amount_and_type(msg, amount, type_):
    data = parse_message(msg)
    assert data["amount"] == amount
    assert data["type"] == type_

def test_parse_payment_method_credit_debit():
    d1 = parse_message("gastei 30 com cartão de crédito")
    d2 = parse_message("gastei 30 com cartão")
    assert d1["payment_method"] == "Cartão de Crédito"
    assert d2["payment_method"] == "Cartão de Débito"

def test_parse_date_keywords_today_and_yesterday():
    d1 = parse_message("gastei 10 hoje")
    d2 = parse_message("gastei 10 ontem")
    assert "date" in d1 and "date" in d2  # formato ISO string

def test_parse_name_cleanup():
    d = parse_message("gastei 50 no mercado com pix hoje")
    # Nome deve ficar algo como "Mercado"
    assert "Mercado" in d["name"]
