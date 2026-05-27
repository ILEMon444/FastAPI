from fastapi import APIRouter, HTTPException

from app.schemas import OperationRequest
from app.repository import wallets as wallets_repository

router = APIRouter()

def add_income(operation: OperationRequest):
# Does have exist
    if wallets_repository.is_wallet_exist(operation.wallet_name):
        raise HTTPException(
            status_code=400,
            detail=f"Wallet '{operation.wallet_name}' doesn't exists"
        )

    # Income
    new_balance = wallets_repository.add_income(operation.wallet_name, operation.amount)

    # Message after adding
    return {
        "message": "Income added",
        "wallet": operation.wallet_name,
        "amount": operation.amount,
        "description": operation.description,
        "new_balance": new_balance,
    }
def add_expense(operation: OperationRequest):
# Does wallet have exist
    if wallets_repository.is_wallet_exist(operation.wallet_name):
        raise HTTPException(
            status_code=400,
            detail=f"Wallet '{operation.wallet_name}' doesn't exists"
        )

    # Does enough money
    balance = wallets_repository.get_wallet_balance_by_name(operation.wallet_name)

    if balance < operation.amount:
        raise HTTPException(
            status_code = 400,
            detail = f"Insufficient funds. Available: {balance}"
        )
    # Outcome
    new_balance = wallets_repository.add_expense(operation.wallet_name, operation.amount)

    # Message after outcoming
    return {
        "message": "Expense added",
        "wallet": operation.wallet_name,
        "amount": operation.amount,
        "description": operation.description,
        "new_balance": new_balance
    }