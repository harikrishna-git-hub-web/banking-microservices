from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.models.account import Account
import logging

logger=logging.getLogger(__name__)

def transfer_money(db: Session, from_acc: int, to_acc: int, amount: float, idem_key: str):

    logger.info(f"Transaction Initiated | from= {from_acc} to= {to_acc} amount={amount}")
    # ✅ 1. Idempotency check
    existing_txn = db.query(Transaction).filter(
        Transaction.idempotency_key == idem_key
    ).first()

    if existing_txn:
        logger.info(f"Duplicate request detected | idem_key={idem_key}")
        return existing_txn

    try:
        # ✅ 2. Lock both accounts (prevents race conditions)
        sender = db.query(Account).filter(Account.id == from_acc).with_for_update().first()
        receiver = db.query(Account).filter(Account.id == to_acc).with_for_update().first()

        if not sender or not receiver:
            logger.error("Account not found")
            raise Exception("Account not found")
        logger.info(f"Balance before | sender={sender.balance}, receiver={receiver.balance}")
        # ✅ 3. Business validation
        if sender.balance < amount:
            logger.warning(f"Insufficient balance | available={sender.balance}, required={amount}")
            raise Exception("Insufficient balance")

        # ✅ 4. Debit & Credit
        sender.balance -= amount
        receiver.balance += amount

        # ✅ 5. Save transaction
        txn = Transaction(
            from_account=from_acc,
            to_account=to_acc,
            amount=amount,
            status="SUCCESS",
            idempotency_key=idem_key
        )

        db.add(txn)

        # ✅ 6. Commit (atomic)
        db.commit()
        db.refresh(txn)
        logger.info(f"Transfer successful | txn_id={txn.id}")


        return txn

    except Exception as e:
        db.rollback()
        raise e