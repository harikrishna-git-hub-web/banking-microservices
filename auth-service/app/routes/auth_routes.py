from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.dependency import get_db

from app.schemas.auth_schema import (
    RegisterRequest,
    LoginRequest
)

from app.services.auth_service import (
    register_user,
    login_user
)

router = APIRouter()


@router.post("/register")
def register(
    req: RegisterRequest,
    db: Session = Depends(get_db)
):

    try:
        return register_user(
            db,
            req.username,
            req.password
        )

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.post("/login")
def login(
    req: LoginRequest,
    db: Session = Depends(get_db)
):

    try:
        return login_user(
            db,
            req.username,
            req.password
        )

    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )