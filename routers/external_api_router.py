from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from dependencies.auth import get_current_user

from models.user import User

from schemas.external_api import (
    ExternalPostResponse,
    ExternalPostListResponse
)

from services.external_api_service import (
    get_external_post,
    get_external_posts
)

router = APIRouter(
    prefix="/external",
    tags=["External API Integration"]
)


@router.get(
    "/posts/{post_id}",
    response_model=ExternalPostResponse
)
def get_external_post_api(
    post_id: int,
    current_user: User = Depends(
        get_current_user
    )
):

    if post_id <= 0:

        raise HTTPException(
            status_code=400,
            detail="Post ID must be greater than zero"
        )

    try:

        post = get_external_post(
            post_id
        )

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="External API is unavailable"
        )

    if post is None:

        raise HTTPException(
            status_code=404,
            detail="Post not found in external API"
        )

    return post


@router.get(
    "/posts",
    response_model=ExternalPostListResponse
)
def get_external_posts_api(
    current_user: User = Depends(
        get_current_user
    )
):

    try:

        posts = get_external_posts()

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="External API is unavailable"
        )

    return {
        "count": len(posts),
        "data": posts
    }