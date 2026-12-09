from fastapi import HTTPException
from app.structures.bst import BinarySearchTree

_products = BinarySearchTree() # key: product_id, value: product data

def create_product(product: dict):
    if not _products.insert(product["id"], product): # insert() returns False if the ID already exists
        raise HTTPException(status_code=409, detail="Product ID already exists")
    return product

def get_product(product_id: int):
    product = _products.search(product_id) # search() returns None if the ID does not exist
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

def find_products(product_ids: list[int]):
    return {product_id: _products.search(product_id) for product_id in product_ids} # None for the IDs that don't exist
