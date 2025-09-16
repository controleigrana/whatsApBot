from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"ok": True}

def test_webhook_returns_parsed_data():
    payload = {"mensagem": "gastei 45 no mercado com cartão hoje"}
    r = client.post("/webhook", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    dados = body["dados"]
    assert dados["amount"] == 45.0
    assert dados["type"] == "expense"
    assert "Mercado" in dados["name"]
