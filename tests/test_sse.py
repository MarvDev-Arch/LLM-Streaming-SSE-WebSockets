from fastapi.testclient import TestClient
from sse.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "Day 2 - SSE Implementation"


def test_sse_endpoint():
    response = client.get("/stream")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    assert "data: Hello!" in response.text