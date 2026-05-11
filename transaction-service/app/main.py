from fastapi import FastAPI
from app.db.database import Base,engine
from app.routes.transaction_routes import router as txn_router
import logging
app=FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(txn_router)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
@app.get("/")
def txns_data():
    return {"detail":"Txns fetched Successfully"}