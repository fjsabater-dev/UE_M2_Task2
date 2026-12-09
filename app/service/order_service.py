from fastapi import HTTPException
from app.service import product_service
from app.structures.linked_list import LinkedList

_orders = LinkedList() # key: order_id, value: order data
_next_id = 1 # Like AUTO_INCREMENT: IDs are never reused, even after deleting an order

def _build_items(items: list[dict]): # Underscore: internal helper, only used in this module
    products = product_service.find_products([item["product_id"] for item in items])

    missing_ids = [product_id for product_id, product in products.items() if product is None]
    if missing_ids: # Report all the missing products at once
        raise HTTPException(status_code=422, detail=f"Products not found: {missing_ids}")

    # Copy the name and price of each product at the moment of the order
    return [
        {
            "product_id": item["product_id"],
            "name": products[item["product_id"]]["name"],
            "price": products[item["product_id"]]["price"],
            "quantity": item["quantity"],
        }
        for item in items
    ]

def _calculate_total(items: list[dict]):
    return round(sum(item["price"] * item["quantity"] for item in items), 2) # round() avoids float errors like 0.1 + 0.2 = 0.30000000000000004

def _find_order(order_id: int):
    order = _orders.find(order_id) # find() returns None if the ID does not exist
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

def create_order(order: dict):
    global _next_id # Needed to modify a module variable inside a function
    items = _build_items(order["items"])
    new_order = {
        "id": _next_id,
        "customer": order["customer"],
        "items": items,
        "total": _calculate_total(items), # Always calculated by the server, never sent by the client
    }
    _orders.append(new_order["id"], new_order)
    _next_id += 1
    return new_order

def get_orders():
    return _orders.to_list()

def get_order(order_id: int):
    return _find_order(order_id)

def update_order(order_id: int, changes: dict):
    if changes["customer"] is None and changes["items"] is None:
        raise HTTPException(status_code=400, detail="No fields provided for update")

    order = _find_order(order_id)

    # Validate the new items before changing anything, so a failed update leaves the order untouched
    items = _build_items(changes["items"]) if changes["items"] is not None else None

    if changes["customer"] is not None:
        order["customer"] = changes["customer"]
    if items is not None:
        order["items"] = items
        order["total"] = _calculate_total(items)
    return order

def delete_order(order_id: int):
    if not _orders.remove(order_id): # remove() returns False if the ID does not exist
        raise HTTPException(status_code=404, detail="Order not found")
