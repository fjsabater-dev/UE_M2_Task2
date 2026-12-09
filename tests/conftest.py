import pytest
from app.service import order_service, product_service
from app.storage import json_storage
from app.structures.bst import BinarySearchTree
from app.structures.linked_list import LinkedList

@pytest.fixture(autouse=True)
def empty_storage(monkeypatch, tmp_path):
    # Each test starts with an empty storage
    monkeypatch.setattr(product_service, "_products", BinarySearchTree())
    monkeypatch.setattr(order_service, "_orders", LinkedList())
    monkeypatch.setattr(order_service, "_next_id", 1) # Otherwise order IDs would depend on previous tests
    monkeypatch.setattr(json_storage, "DATA_DIR", tmp_path) # tmp_path: temporary folder, so tests never touch the real data
