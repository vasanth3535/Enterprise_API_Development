import httpx

from sqlalchemy import text
from sqlalchemy.orm import Session



def check_database(
    db: Session
):

    try:

        db.execute(
            text("SELECT 1")
        )

        return "UP"

    except Exception:

        return "DOWN"


def check_cache():

    try:

        import redis

        client = redis.Redis(
            host="localhost",
            port=6379,
            decode_responses=True
        )

        client.ping()

        return "UP"

    except Exception:

        return "DOWN"


def check_external_api():

    try:

        response = httpx.get(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=5
        )

        if response.status_code == 200:

            return "UP"

        return "DOWN"

    except Exception:

        return "DOWN"


def get_health_status(
    db: Session
):

    database_status = check_database(
        db
    )

    cache_status = check_cache()

    external_api_status = (
        check_external_api()
    )

    if (
        database_status == "UP"
        and cache_status == "UP"
        and external_api_status == "UP"
    ):

        overall_status = "healthy"

    else:

        overall_status = "unhealthy"

    return {
        "status": overall_status,
        "database": database_status,
        "cache": cache_status,
        "external_api": external_api_status
    }