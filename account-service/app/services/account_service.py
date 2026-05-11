from sqlalchemy.orm import Session
from app.models.account import Account

def create_account(db:Session, name:str, balance:float):
    account=Account(name=name, balance=balance)
    db.add(account)
    db.commit()
    db.refresh(account)
    return account

def get_account(db:Session, account_id:int):
    return db.query(Account).filter(Account.id == account_id).first()


def get_balance(db:Session, account_id:int):
    account = db.query(Account).filter(Account.id == account_id).first()

    if account:
        return account.balance
    return None

