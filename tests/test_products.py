from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

PRODUCT = {"id": 10, "name": "Keyboard", "description": "Mechanical keyboard", "price": 49.99}

def test_create_product_returns_201():
    response = client.post("/products", json=PRODUCT)
    assert response.status_code == 201
    assert response.json() == PRODUCT

def test_create_product_without_description():
    response = client.post("/products", json={"id": 11, "name": "Mouse", "price": 19.99})
    assert response.status_code == 201
    assert response.json()["description"] is None

def test_create_duplicated_product_returns_409():
    client.post("/products", json=PRODUCT)
    response = client.post("/products", json=PRODUCT)
    assert response.status_code == 409

def test_create_product_with_invalid_price_returns_422():
    response = client.post("/products", json={**PRODUCT, "price": 0})
    assert response.status_code == 422

def test_create_product_without_name_returns_422():
    response = client.post("/products", json={"id": 12, "price": 5.0})
    assert response.status_code == 422

def test_get_product_returns_200():
    client.post("/products", json=PRODUCT)
    response = client.get("/products/10")
    assert response.status_code == 200
    assert response.json() == PRODUCT

def test_get_missing_product_returns_404():
    response = client.get("/products/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}
