from pydantic import BaseModel


class CustomerV2Response(BaseModel):

    customer_id: int
    customer_name: str
    email_address: str
    status: str