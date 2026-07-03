from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from products.handlers import (
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product,
)

products_router = APIRouter()

class ProductCreate(BaseModel):
    name: str
    price: float
    category: str

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None

@products_router.get("/products", response_model=list)
def list_products():
    return get_all_products()

@products_router.get("/products/{product_id}", response_model=dict)
def get_product(product_id: int):
    product = get_product_by_id(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@products_router.post("/products", response_model=dict)
def create_product_route(product: ProductCreate):
    return create_product(product.name, product.price, product.category)

@products_router.put("/products/{product_id}", response_model=dict)
def update_product_route(product_id: int, product: ProductUpdate):
    updated = update_product(
        product_id,
        name=product.name,
        price=product.price,
        category=product.category,
    )
    if updated is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

@products_router.delete("/products/{product_id}")
def delete_product_route(product_id: int):
    if not delete_product(product_id):
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted"}