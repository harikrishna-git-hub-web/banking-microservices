from sqlalchemy import Column, Integer, Numeric
from app.db.database import Base

class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    balance = Column(Numeric(12, 2), nullable=False)