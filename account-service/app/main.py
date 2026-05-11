from fastapi import FastAPI
from app.db.database import engine,Base
from app.routes.account_routes import router as account_router
from app.models import account
app=FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(account_router)
