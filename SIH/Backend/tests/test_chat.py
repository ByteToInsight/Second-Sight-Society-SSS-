from fastapi.testclient import TestClient
from apps.main import app

client = TestClient(app)

def test_extract_symptom():
    resp = client.post("/chat/extract", json={"session_id": "s1", "text": "I have a fever and cough"})
    assert resp.status_code == 200
    data = resp.json()
    assert "extracted" in data
    # At least one known symptom should be extracted
    assert any(v == 1 for v in data["extracted"].values())

def test_ask_next():
    resp = client.post("/chat/ask_next", json={"session_id": "s1"})
    assert resp.status_code == 200
    data = resp.json()
    assert "next_question" in data
