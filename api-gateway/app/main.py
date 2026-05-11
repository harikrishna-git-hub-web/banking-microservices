from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.gateway_routes import router

app = FastAPI(
    title="API Gateway"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(router)