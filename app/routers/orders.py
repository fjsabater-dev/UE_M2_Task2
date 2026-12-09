from fastapi import APIRouter
from app.schemas.order import OrderCreate, OrderUpdate
from app.service import order_service

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("", status_code=201)
async def create_order(order: OrderCreate):
    return order_service.create_order(order.model_dump()) # model_dump() also converts the nested items into dicts

@router.get("")
async def get_orders():
    return order_service.get_orders()

@router.get("/{order_id}")
async def get_order(order_id: int):
    return order_service.get_order(order_id)

@router.put("/{order_id}")
async def update_order(order_id: int, order: OrderUpdate):
    return order_service.update_order(order_id, order.model_dump()) # Returns the whole order (not only id + message like Task1): the total may have changed

@router.delete("/{order_id}")
async def delete_order(order_id: int):
    order_service.delete_order(order_id)
    return {"id": order_id, "message": "Order deleted successfully"} # Plain dict instead of JSONResponse (Task1): same 200 response, less code
