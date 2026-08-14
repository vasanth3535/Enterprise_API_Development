from datetime import datetime

from pydantic import BaseModel


class ProductCreate(BaseModel):

    name: str
    total_stock: int


class ProductResponse(BaseModel):

    id: int
    name: str
    total_stock: int
    available_stock: int
    created_at: datetime

    class Config:
        from_attributes = True


class ReservationCreate(BaseModel):

    product_id: int
    quantity: int


class ReservationResponse(BaseModel):

    id: int
    product_id: int
    reserved_by: str
    quantity: int
    status: str
    expires_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True