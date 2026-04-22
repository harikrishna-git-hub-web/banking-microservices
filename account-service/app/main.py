from fastapi import FastAPI
from app.db.database import engine,Base

from app.models import account
app=FastAPI()

Base.metadata.create_all(bind=engine)
@app.get("/accounts")
def get_accounts():
    return {"detail":"Account service working now"}