from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_returns_api_info():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "Orders Management API"
    assert response.json()["documentation"] == "/docs"
