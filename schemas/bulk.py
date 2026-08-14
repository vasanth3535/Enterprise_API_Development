from pydantic import BaseModel


class BulkCustomerItem(BaseModel):

    id: int | None = None
    name: str
    email: str


class BulkCustomerRequest(BaseModel):

    customers: list[BulkCustomerItem]