from fastapi import FastAPI
import os

app = FastAPI()

# Include routes in app
from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)


