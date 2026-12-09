from fastapi import FastAPI
from app.routers import health, root, products, orders

# Create the FastAPI application and include the routers
app = FastAPI(
    # Swagger information
    title="Orders Management API",
    description="REST API for managing products and orders of an online store.",
  )

# Include the default router, the health router, the products router and the orders router in the main app
app.include_router(root.router)
app.include_router(health.router)
app.include_router(products.router)
app.include_router(orders.router)
