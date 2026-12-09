import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

ORDER = {"customer": "Alba", "items": [{"product_id": 10, "quantity": 2}, {"product_id": 20, "quantity": 1}]}

@pytest.fixture # Not autouse: only runs in the tests that ask for it as a parameter
def products():
    client.post("/products", json={"id": 10, "name": "Keyboard", "price": 49.99})
    client.post("/products", json={"id": 20, "name": "Monitor", "price": 199.0})

def test_create_order_returns_201(products):
    response = client.post("/orders", json=ORDER)
    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "customer": "Alba",
        "items": [
            {"product_id": 10, "name": "Keyboard", "price": 49.99, "quantity": 2},
            {"product_id": 20, "name": "Monitor", "price": 199.0, "quantity": 1},
        ],
        "total": 298.98,
    }

def test_create_order_with_missing_products_returns_422(products):
    order = {"customer": "Alba", "items": [{"product_id": 30, "quantity": 1}, {"product_id": 40, "quantity": 1}]}
    response = client.post("/orders", json=order)
    assert response.status_code == 422
    assert response.json() == {"detail": "Products not found: [30, 40]"}

def test_create_order_with_duplicated_product_returns_422(products):
    order = {"customer": "Alba", "items": [{"product_id": 10, "quantity": 1}, {"product_id": 10, "quantity": 2}]}
    response = client.post("/orders", json=order)
    assert response.status_code == 422

def test_create_order_without_items_returns_422():
    response = client.post("/orders", json={"customer": "Alba", "items": []})
    assert response.status_code == 422

def test_create_order_with_invalid_quantity_returns_422(products):
    response = client.post("/orders", json={"customer": "Alba", "items": [{"product_id": 10, "quantity": 0}]})
    assert response.status_code == 422

def test_get_orders_returns_all_orders(products):
    assert client.get("/orders").json() == []
    client.post("/orders", json=ORDER)
    client.post("/orders", json=ORDER)
    response = client.get("/orders")
    assert response.status_code == 200
    assert [order["id"] for order in response.json()] == [1, 2]

def test_get_order_returns_200(products):
    client.post("/orders", json=ORDER)
    response = client.get("/orders/1")
    assert response.status_code == 200
    assert response.json()["customer"] == "Alba"

def test_get_missing_order_returns_404():
    response = client.get("/orders/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Order not found"}

def test_update_order_customer(products):
    client.post("/orders", json=ORDER)
    response = client.put("/orders/1", json={"customer": "Bob"})
    assert response.status_code == 200
    assert response.json()["customer"] == "Bob"
    assert response.json()["total"] == 298.98

def test_update_order_items_recalculates_total(products):
    client.post("/orders", json=ORDER)
    response = client.put("/orders/1", json={"items": [{"product_id": 10, "quantity": 1}]})
    assert response.status_code == 200
    assert response.json()["total"] == 49.99

def test_update_order_without_fields_returns_400(products):
    client.post("/orders", json=ORDER)
    response = client.put("/orders/1", json={})
    assert response.status_code == 400

def test_update_missing_order_returns_404():
    response = client.put("/orders/999", json={"customer": "Bob"})
    assert response.status_code == 404

def test_failed_update_leaves_order_untouched(products):
    client.post("/orders", json=ORDER)
    response = client.put("/orders/1", json={"customer": "Bob", "items": [{"product_id": 30, "quantity": 1}]})
    assert response.status_code == 422
    assert client.get("/orders/1").json()["customer"] == "Alba"

def test_delete_order_returns_200(products):
    client.post("/orders", json=ORDER)
    response = client.delete("/orders/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "message": "Order deleted successfully"}
    assert client.get("/orders/1").status_code == 404

def test_delete_missing_order_returns_404():
    response = client.delete("/orders/999")
    assert response.status_code == 404

def test_order_ids_are_not_reused(products):
    client.post("/orders", json=ORDER)
    client.delete("/orders/1")
    response = client.post("/orders", json=ORDER)
    assert response.json()["id"] == 2
