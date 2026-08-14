from pydantic import BaseModel


class DuplicateCustomer(BaseModel):

    field: str
    value: str
    count: int