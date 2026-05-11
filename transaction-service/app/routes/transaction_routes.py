from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.dependency import get_db
from app.schemas.transaction_schema import TransferRequest
from app.services.transaction_service import transfer_money

router = APIRouter()

@router.post("/transfer")
def transfer(req:TransferRequest, db:Session=Depends(get_db)):
    try:
        txn=transfer_money(
            db,
            req.from_account,
            req.to_account,
            req.amount,
            req.idempotency_key
        )
        return txn
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))