from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.models.user import User
from app.auth.jwt_handler import create_access_token

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def register_user(db: Session, username: str, password: str):

    existing_user = db.query(User).filter(
        User.username == username
    ).first()

    if existing_user:
        raise Exception("Username already exists")

    hashed_password = pwd_context.hash(password)

    user = User(
        username=username,
        password=hashed_password
    )

    db.add(user)

    db.commit()

    db.refresh(user)

    return user


def login_user(db: Session, username: str, password: str):

    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:
        raise Exception("Invalid username")

    valid_password = pwd_context.verify(
        password,
        user.password
    )

    if not valid_password:
        raise Exception("Invalid password")

    token = create_access_token({
        "sub": user.username
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }