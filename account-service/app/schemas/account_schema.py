from pydantic import BaseModel
from datetime import datetime

class AccountCreate(BaseModel):
    name:str
    balance:float

class AccountResponse(BaseModel):
    id:int
    name:str
    balance:float
    created_at:datetime

    class Config:
        from_attributes=True