from pydantic import BaseModel


class ExternalPostResponse(BaseModel):

    post_id: int
    user_id: int
    title: str
    body: str


class ExternalPostListResponse(BaseModel):

    count: int
    data: list[ExternalPostResponse]