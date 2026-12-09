from fastapi import HTTPException
from app.storage import json_storage
from app.structures.bst import BinarySearchTree

PRODUCTS_FILE = "products.json"

_products = BinarySearchTree() # key: product_id, value: product data

def load_products():
    for product in json_storage.load(PRODUCTS_FILE, []):
        _products.insert(product["id"], product)

def _save_products():
    json_storage.save(PRODUCTS_FILE, _products.preorder()) # Pre-order, not in-order: sorted IDs would degenerate the tree when loading

def create_product(product: dict):
    if not _products.insert(product["id"], product): # insert() returns False if the ID already exists
        raise HTTPException(status_code=409, detail="Product ID already exists")
    _save_products()
    return product

def get_product(product_id: int):
    product = _products.search(product_id) # search() returns None if the ID does not exist
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

def find_products(product_ids: list[int]):
    return {product_id: _products.search(product_id) for product_id in product_ids} # None for the IDs that don't exist
