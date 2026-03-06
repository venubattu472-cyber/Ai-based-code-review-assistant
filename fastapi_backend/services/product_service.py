from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

# Example of a simple product model
class Product(BaseModel):
    name: str
    description: str
    price: float

# A mock database (in-memory for simplicity)
fake_products_db = {}

@router.post("/products")
async def create_product(product: Product):
    product_id = len(fake_products_db) + 1
    fake_products_db[product_id] = product
    return {"message": "Product created successfully", "product_id": product_id, "product": product}

@router.get("/products/{product_id}")
async def get_product(product_id: int):
    product = fake_products_db.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"product": product}

@router.get("/products")
async def list_products():
    return {"products": list(fake_products_db.values())}

@router.put("/products/{product_id}")
async def update_product(product_id: int, product: Product):
    if product_id not in fake_products_db:
        raise HTTPException(status_code=404, detail="Product not found")
    
    fake_products_db[product_id] = product
    return {"message": "Product updated successfully", "product": product}

@router.delete("/products/{product_id}")
async def delete_product(product_id: int):
    if product_id not in fake_products_db:
        raise HTTPException(status_code=404, detail="Product not found")
    
    del fake_products_db[product_id]
    return {"message": "Product deleted successfully"}
