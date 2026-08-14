import logging



LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)s | "
    "request_id=%(request_id)s | "
    "%(message)s"
)



class RequestIdFilter(
    logging.Filter
):

    def filter(
        self,
        record
    ):

        if not hasattr(
            record,
            "request_id"
        ):

            record.request_id = "-"

        return True



def setup_logging():

    formatter = logging.Formatter(
        LOG_FORMAT
    )

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(
        formatter
    )

    console_handler.addFilter(
        RequestIdFilter()
    )

    logger = logging.getLogger(
        "enterprise_api"
    )

    logger.setLevel(
        logging.INFO
    )

    logger.handlers.clear()

    logger.addHandler(
        console_handler
    )

    logger.propagate = False

    return logger