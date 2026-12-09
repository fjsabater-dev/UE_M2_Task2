from pydantic import BaseModel, Field, field_validator

def check_no_duplicated_products(items): # Shared by OrderCreate and OrderUpdate
    product_ids = [item.product_id for item in items]
    if len(product_ids) != len(set(product_ids)): # A set removes duplicates
        raise ValueError("The same product appears more than once in the order") # ValueError -> 422
    return items

class OrderItem(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)

class OrderCreate(BaseModel):
    customer: str = Field(..., min_length=1, max_length=100)
    items: list[OrderItem] = Field(..., min_length=1) # Nested schema: each item is validated as an OrderItem

    @field_validator("items") # Custom validation that runs after the Field checks
    @classmethod
    def validate_items(cls, items):
        return check_no_duplicated_products(items)

class OrderUpdate(BaseModel):
    customer: str | None = Field(None, min_length=1, max_length=100)
    items: list[OrderItem] | None = Field(None, min_length=1)

    @field_validator("items")
    @classmethod
    def validate_items(cls, items):
        if items is None: # An explicit null also runs the validator
            return items
        return check_no_duplicated_products(items)
