from fastapi import HTTPException

# Provisional storage: it will be replaced by a binary search tree (BST)
_products = {} # product_id -> product data

def create_product(product: dict):
    if product["id"] in _products: # Avoid duplicated product IDs
        raise HTTPException(status_code=409, detail="Product ID already exists")

    _products[product["id"]] = product # Save the product using its ID as key
    return product

def get_product(product_id: int):
    product = _products.get(product_id) # get() returns None if the ID does not exist
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
