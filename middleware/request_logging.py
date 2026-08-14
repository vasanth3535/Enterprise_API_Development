import logging
import time
import uuid

from fastapi import Request


logger = logging.getLogger(
    "enterprise_api"
)


# ==================================================
# REQUEST LOGGING MIDDLEWARE
# ==================================================

async def request_logging_middleware(
    request: Request,
    call_next
):

    request_id = str(
        uuid.uuid4()
    )

    request.state.request_id = request_id

    start_time = time.time()

    logger.info(
        "Request started | "
        f"method={request.method} | "
        f"path={request.url.path}",
        extra={
            "request_id": request_id
        }
    )

    try:

        response = await call_next(
            request
        )

        process_time = (
            time.time() - start_time
        )

        logger.info(
            "Request completed | "
            f"method={request.method} | "
            f"path={request.url.path} | "
            f"status_code={response.status_code} | "
            f"time={process_time:.4f}s",
            extra={
                "request_id": request_id
            }
        )

        response.headers[
            "X-Request-ID"
        ] = request_id

        return response

    except Exception as error:

        process_time = (
            time.time() - start_time
        )

        logger.error(
            "Request failed | "
            f"method={request.method} | "
            f"path={request.url.path} | "
            f"time={process_time:.4f}s | "
            f"error={str(error)}",
            extra={
                "request_id": request_id
            }
        )

        raise