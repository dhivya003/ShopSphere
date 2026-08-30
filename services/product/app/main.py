from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(
    title="ShopSphere Product Service",
    description="Product management API for ShopSphere",
    version="1.0.0",
)


class Product(BaseModel):
    name: str
    description: str
    price: float
    stock: int


products = [
    {
        "id": 1,
        "name": "Laptop",
        "description": "Business laptop",
        "price": 75000,
        "stock": 10
    },
    {
        "id": 2,
        "name": "Wireless Mouse",
        "description": "Ergonomic wireless mouse",
        "price": 1500,
        "stock": 50
    }
]


@app.get("/")
def root():
    return {
        "message": "ShopSphere Product Service"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "product-service"
    }


@app.get("/products")
def get_products():
    return products


@app.get("/products/{product_id}")
def get_product(product_id: int):

    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


@app.post("/products")
def create_product(product: Product):

    new_product = {
        "id": len(products) + 1,
        **product.model_dump()
    }

    products.append(new_product)

    return new_product


@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    for product in products:
        if product["id"] == product_id:
            products.remove(product)

            return {
                "message": "Product deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )