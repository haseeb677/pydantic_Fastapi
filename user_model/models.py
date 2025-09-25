from pydantic import BaseModel, Field

class Product(BaseModel):
    id: int = Field(..., description="Unique product ID")
    name: str = Field(..., min_length=2, description="Product name")
    price: float = Field(..., gt=0, description="Product price")
    in_stock: bool = Field(..., description="Availability of product")
