from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routers import health, root, products, orders
from app.service import order_service, product_service

@asynccontextmanager
async def lifespan(app: FastAPI): # Code that runs when the API starts (before yield) and stops (after yield)
    product_service.load_products()
    order_service.load_orders()
    yield

# Create the FastAPI application and include the routers
app = FastAPI(
    # Swagger information
    title="Orders Management API",
    description="REST API for managing products and orders of an online store.",
    version="1.0.0",
    lifespan=lifespan,
  )

# Include the default router, the health router, the products router and the orders router in the main app
app.include_router(root.router)
app.include_router(health.router)
app.include_router(products.router)
app.include_router(orders.router)
