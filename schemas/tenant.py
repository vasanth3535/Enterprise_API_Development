from pydantic import BaseModel


class TenantCreate(BaseModel):

    name: str
    company_code: str


class TenantResponse(BaseModel):

    id: int
    name: str
    company_code: str
    is_active: str

    class Config:
        from_attributes = True


class TenantCustomerCreate(BaseModel):

    name: str
    email: str


class TenantCustomerResponse(BaseModel):

    id: int
    tenant_id: int
    name: str
    email: str
    status: str

    class Config:
        from_attributes = True