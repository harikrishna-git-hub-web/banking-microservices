from sqlalchemy import Column, Integer, String, Numeric, DateTime
from datetime import datetime
from app.db.database import Base

class Account(Base):
    __tablename__="accounts"

    id = Column(Integer, primary_key=True, index=True)
    name=Column(String,nullable=False)
    balance=Column(Numeric, default=0)
    created_at=Column(DateTime, default=datetime.now())