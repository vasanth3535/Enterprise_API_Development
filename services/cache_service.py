import json

import redis


redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


def get_cache(
    key: str
):

    try:

        data = redis_client.get(
            key
        )

        if data is None:

            return None

        return json.loads(
            data
        )

    except Exception:

        return None



def set_cache(
    key: str,
    data,
    expire_seconds: int = 300
):

    try:

        redis_client.setex(
            key,
            expire_seconds,
            json.dumps(data)
        )

    except Exception:

        pass


def delete_cache(
    key: str
):

    try:

        redis_client.delete(
            key
        )

    except Exception:

        pass