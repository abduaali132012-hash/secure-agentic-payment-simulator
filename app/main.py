from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

from app.core.payment_rules import check_payment
from app.database.database import (
    initialize_database,
    get_all_payments,
    create_payment as db_create_payment,
    get_payment_by_id,
    delete_payment_by_id,
    update_payment_by_id,
)

app = FastAPI(
    title="Secure Agentic Payment Simulator",
    description="A simulated payment API for learning",
    version="1.0.0",
)

initialize_database()

daily_spending = 0


class PaymentRequest(BaseModel):
    merchant: str = Field(min_length=1)
    amount: float = Field(gt=0)

    @field_validator("merchant")
    @classmethod
    def validate_merchant(cls, value):
        if not value.strip():
            raise ValueError("Merchant name cannot be empty or spaces")

        return value.strip()


class PaymentUpdate(BaseModel):
    merchant: str = Field(min_length=1)
    amount: float = Field(gt=0)

    @field_validator("merchant")
    @classmethod
    def validate_merchant(cls, value):
        if not value.strip():
            raise ValueError("Merchant name cannot be empty or spaces")

        return value.strip()


@app.get("/")
def root():
    return {
        "message": "Welcome to the Secure Agentic Payment Simulator API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }


@app.post(
    "/payments",
    responses={
        400: {
            "description": "Rejected payment",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "REJECTED: Unauthorized merchant",
                    }
                }
            },
        }
    },
)
def create_payment(payment: PaymentRequest):
    global daily_spending

    merchant = payment.merchant.strip()

    decision = check_payment(
        merchant,
        payment.amount,
        daily_spending,
    )

    if decision.startswith("REJECTED"):
        raise HTTPException(
            status_code=400,
            detail=decision,
        )

    if decision == "APPROVED":
        daily_spending += payment.amount

    payment_id = db_create_payment(
        merchant=merchant,
        amount=payment.amount,
        decision=decision,
    )

    saved_payment = get_payment_by_id(payment_id)

    return dict(saved_payment)


@app.get("/payments")
def get_payments():
    db_payments = get_all_payments()
    return [dict(payment) for payment in db_payments]


@app.put("/payments/{payment_id}")
def update_payment(payment_id: int):

    existing_payment = get_payment_by_id(payment_id)

    if existing_payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found",
        )

    raise HTTPException(
        status_code=403,
        detail="Payment records cannot be modified",
    )


@app.get("/payments/{payment_id}")
def get_payment(payment_id: int):
    payment = get_payment_by_id(payment_id)

    if payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found",
        )

    return dict(payment)


@app.delete("/payments/{payment_id}")
def delete_payment(payment_id: int):
    deleted = delete_payment_by_id(payment_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Payment not found",
        )

    return {
        "message": "Payment deleted successfully",
        "payment_id": payment_id,
    }