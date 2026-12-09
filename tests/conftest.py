import pytest
from app.service import product_service

@pytest.fixture(autouse=True)
def empty_products(monkeypatch):
    # Each test starts with an empty product storage
    monkeypatch.setattr(product_service, "_products", {})
