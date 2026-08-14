from pydantic import BaseModel


class CustomerV1Response(BaseModel):

    id: int
    name: str
    email: str

    class Config:
        from_attributes = True