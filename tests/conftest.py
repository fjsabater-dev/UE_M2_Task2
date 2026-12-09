import pytest
from app.service import order_service, product_service
from app.structures.bst import BinarySearchTree
from app.structures.linked_list import LinkedList

@pytest.fixture(autouse=True)
def empty_storage(monkeypatch):
    # Each test starts with an empty storage
    monkeypatch.setattr(product_service, "_products", BinarySearchTree())
    monkeypatch.setattr(order_service, "_orders", LinkedList())
    monkeypatch.setattr(order_service, "_next_id", 1) # Otherwise order IDs would depend on previous tests
