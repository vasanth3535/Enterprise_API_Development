from datetime import datetime

from pydantic import BaseModel


class PaymentCreate(BaseModel):

    order_id: str
    amount: float
    payment_method: str


class PaymentResponse(BaseModel):

    id: int
    order_id: str
    amount: float
    payment_method: str
    status: str
    idempotency_key: str
    paid_by: str
    created_at: datetime

    class Config:
        from_attributes = True