# ShopSphere Product Service

The Product Service manages products and inventory information for ShopSphere.

## Responsibilities

- Retrieve products
- Retrieve individual products
- Create products
- Delete products
- Provide application health information

## Technology

- Python
- FastAPI
- Uvicorn

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Service information |
| GET | /health | Health check |
| GET | /products | List products |
| GET | /products/{id} | Get product |
| POST | /products | Create product |
| DELETE | /products/{id} | Delete product |

## Run Locally

```bash
uvicorn app.main:app --reload