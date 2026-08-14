from services.cache_service import (
    get_cache,
    set_cache,
    delete_cache
)


CUSTOMER_CACHE_KEY = "customers:all"


def get_customer_cache():

    return get_cache(
        CUSTOMER_CACHE_KEY
    )



def set_customer_cache(
    customers
):

    data = []

    for customer in customers:

        data.append(
            {
                "id": customer.id,
                "name": customer.name,
                "email": customer.email,
                "status": customer.status
            }
        )

    set_cache(
        CUSTOMER_CACHE_KEY,
        data,
        300
    )



def invalidate_customer_cache():

    delete_cache(
        CUSTOMER_CACHE_KEY
    )