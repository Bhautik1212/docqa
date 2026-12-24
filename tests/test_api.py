from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_root_serves_ui():
    r = client.get("/")
    assert r.status_code == 200
    assert "text/html" in r.headers["content-type"]
    assert "DocQA" in r.text

def test_answers_with_source():
    r = client.post("/ask", json={"question": "How long does standard shipping take?"}).json()
    assert r["sources"][0]["source"] == "shipping.md"

def test_unknown_question():
    r = client.post("/ask", json={"question": "Who is the chief executive?"}).json()
    assert r["sources"] == []

def test_rejects_empty():
    assert client.post("/ask", json={"question": ""}).status_code == 422
