from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.account import Account
from app.schemas.account_schema import AccountCreate, AccountResponse
from app.services import account_service
from app.db.dependency import get_db

router=APIRouter()

@router.post("/account/create", response_model=AccountResponse)
def create_account(account:AccountCreate, db:Session=Depends(get_db)):
    if account.balance <0:
        raise HTTPException(status_code=400, detail="Balance amount can't be negative")
    return account_service.create_account(db, account.name, account.balance)

@router.get("/account/{account_id}")
def get_account(account_id:int, db:Session=Depends(get_db)):
    account=account_service.get_account(db, account_id)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account

@router.get("/account/{account_id}/balance")
def get_balance(account_id:int, db:Session = Depends(get_db)):
    balance=account_service.get_balance(db,account_id)
    if balance is None:
        raise HTTPException(status_code=404, detail="Account not found")
    return {"balance":balance}

@router.get("/accounts")
def fetch_all_accounts(db:Session = Depends(get_db)):
    accounts=db.query(Account).all()
    return accounts

@router.get("/account/{account_id}/balance")
def get_balance(account_id: int, db: Session = Depends(get_db)):

    account = db.query(Account).filter(
        Account.id == account_id
    ).first()

    if not account:

        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    return {
        "account_id": account.id,
        "name": account.name,
        "balance": float(account.balance)
    }