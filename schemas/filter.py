from pydantic import BaseModel


class CustomerFilter(BaseModel):

    field: str
    operator: str
    value: str