from fastapi import APIRouter
from app.schemas.product import ProductCreate
from app.service import product_service

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("", status_code=201)
async def create_product(product: ProductCreate):
    return product_service.create_product(product.model_dump()) # model_dump() converts the Pydantic model into a dict

@router.get("/{product_id}")
async def get_product(product_id: int):
    return product_service.get_product(product_id)
