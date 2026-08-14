from pydantic import BaseModel


class PermissionCreate(BaseModel):

    name: str
    description: str | None = None


class PermissionResponse(BaseModel):

    id: int
    name: str
    description: str | None

    class Config:
        from_attributes = True


class PermissionAssign(BaseModel):

    username: str
    permission_name: str


class PermissionAssignResponse(BaseModel):

    message: str
    username: str
    permission_name: str


class MyPermissionResponse(BaseModel):

    username: str
    permissions: list[str]