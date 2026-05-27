from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas import OperationRequest
from app.repository import wallets as wallets_repository

router = APIRouter()

def add_income(db: Session, operation: OperationRequest):
# Does have exist
    if wallets_repository.is_wallet_exist(db, operation.wallet_name):
        raise HTTPException(
            status_code=400,
            detail=f"Wallet '{operation.wallet_name}' doesn't exists"
        )

    # Income
    wallet = wallets_repository.add_income(db, operation.wallet_name, operation.amount)

    db.commit()
        # Message after adding
    return {
        "message": "Income added",
        "wallet": operation.wallet_name,
        "amount": operation.amount,
        "description": operation.description,
        "new_balance": wallet.balance,
    }

def add_expense(db: Session, operation: OperationRequest):
# Does wallet have exist
    if wallets_repository.is_wallet_exist(db, operation.wallet_name):
        raise HTTPException(
            status_code=400,
            detail=f"Wallet '{operation.wallet_name}' doesn't exists"
        )

            # Does enough money
    wallet = wallets_repository.get_wallet_balance_by_name(db, operation.wallet_name)

    db.commit()
    if wallet.balance < operation.amount:
        raise HTTPException(
            status_code = 400,
            detail = f"Insufficient funds. Available: {wallet.balance}"
        )
            # Outcome
    wallet = wallets_repository.add_expense(db, operation.wallet_name, operation.amount)

            # Message after outcoming
    return {
        "message": "Expense added",
        "wallet": operation.wallet_name,
        "amount": operation.amount,
        "description": operation.description,
        "new_balance": wallet.balance,
    }
    