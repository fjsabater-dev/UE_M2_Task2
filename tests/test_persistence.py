from fastapi.testclient import TestClient
from app.main import app
from app.service import order_service, product_service
from app.storage import json_storage
from app.structures.bst import BinarySearchTree
from app.structures.linked_list import LinkedList

client = TestClient(app)

ORDER = {"customer": "Alba", "items": [{"product_id": 50, "quantity": 1}]}

def restart(monkeypatch):
    # Simulates a restart: empty structures in memory, then load the JSON files
    monkeypatch.setattr(product_service, "_products", BinarySearchTree())
    monkeypatch.setattr(order_service, "_orders", LinkedList())
    monkeypatch.setattr(order_service, "_next_id", 1)
    product_service.load_products()
    order_service.load_orders()

def test_products_survive_a_restart_with_the_same_tree(monkeypatch):
    for product_id in [50, 30, 70, 20]:
        client.post("/products", json={"id": product_id, "name": f"Product {product_id}", "price": 10.0})
    restart(monkeypatch)
    assert client.get("/products/20").status_code == 200
    assert product_service._products.root.key == 50
    assert product_service._products.height() == 3

def test_orders_survive_a_restart(monkeypatch):
    client.post("/products", json={"id": 50, "name": "Keyboard", "price": 49.99})
    client.post("/orders", json=ORDER)
    client.post("/orders", json=ORDER)
    client.put("/orders/1", json={"customer": "Bob"})
    restart(monkeypatch)
    response = client.get("/orders")
    assert [order["id"] for order in response.json()] == [1, 2]
    assert response.json()[0]["customer"] == "Bob"

def test_order_ids_are_not_reused_after_a_restart(monkeypatch):
    client.post("/products", json={"id": 50, "name": "Keyboard", "price": 49.99})
    client.post("/orders", json=ORDER)
    client.post("/orders", json=ORDER)
    client.delete("/orders/2")
    restart(monkeypatch)
    assert client.post("/orders", json=ORDER).json()["id"] == 3

def test_data_is_loaded_when_the_api_starts(tmp_path):
    (tmp_path / "products.json").write_text('[{"id": 10, "name": "Mouse", "description": null, "price": 19.99}]', encoding="utf-8")
    with TestClient(app) as started_client: # "with" runs the lifespan, like starting the server
        assert started_client.get("/products/10").json()["name"] == "Mouse"

def test_save_error_returns_500(monkeypatch, tmp_path):
    blocker = tmp_path / "blocker"
    blocker.write_text("")
    monkeypatch.setattr(json_storage, "DATA_DIR", blocker)
    response = client.post("/products", json={"id": 10, "name": "Mouse", "price": 19.99})
    assert response.status_code == 500
    assert response.json() == {"detail": "Data could not be saved"}
