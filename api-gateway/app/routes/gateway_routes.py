from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
import requests # type: ignore

from app.core.config import (
    TRANSACTION_SERVICE_URL,
    ACCOUNT_SERVICE_URL
)

from app.auth.jwt_validator import verify_jwt

router = APIRouter()


class AccountCreate(BaseModel):
    name: str
    balance: float


class TransferRequest(BaseModel):
    from_account: int
    to_account: int
    amount: float
    idempotency_key: str


# 🔓 Public API
@router.post("/account/create")
async def create_account(
    request: AccountCreate,
    user=Depends(verify_jwt)
):

    response = requests.post(
        f"{ACCOUNT_SERVICE_URL}/account/create",
        json=request.model_dump()
    )

    return response.json()
# 🔐 Protected API
@router.post("/transfer")
async def transfer(
    request: TransferRequest,
    user=Depends(verify_jwt)
):

    try:

        response = requests.post(
            f"{TRANSACTION_SERVICE_URL}/transfer",
            json=request.model_dump()
        )

        return response.json()

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )