from pydantic import BaseModel
from decimal import Decimal
class TransferRequest(BaseModel):
    from_account: int
    to_account: int
    amount: Decimal
    idempotency_key: str