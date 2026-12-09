from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    id: int = Field(..., gt=0) # ... means required field. The client sends the ID (like a product code): sequential IDs would unbalance the BST
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500) # None means optional field
    price: float = Field(..., gt=0)
