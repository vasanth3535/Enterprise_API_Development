from fastapi import HTTPException


ALLOWED_FIELDS = [
    "name",
    "email",
    "status"
]


ALLOWED_OPERATORS = [
    "equals",
    "contains",
    "starts_with",
    "ends_with",
    "gt",
    "lt",
    "gte",
    "lte"
]


ALLOWED_SORT_FIELDS = [
    "id",
    "name",
    "email",
    "status"
]


def validate_filter_parameters(
    fields: list[str],
    operators: list[str],
    values: list[str]
):

    if not fields:

        raise HTTPException(
            status_code=400,
            detail="At least one filter field is required"
        )

    if len(fields) != len(operators):

        raise HTTPException(
            status_code=400,
            detail="Number of fields and operators must match"
        )

    if len(fields) != len(values):

        raise HTTPException(
            status_code=400,
            detail="Number of fields and values must match"
        )

    for field in fields:

        if field not in ALLOWED_FIELDS:

            raise HTTPException(
                status_code=400,
                detail=f"Invalid filter field: {field}"
            )

    for operator in operators:

        if operator not in ALLOWED_OPERATORS:

            raise HTTPException(
                status_code=400,
                detail=f"Invalid filter operator: {operator}"
            )

    return True


def validate_sort_field(
    sort_by: str
):

    if sort_by not in ALLOWED_SORT_FIELDS:

        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort field: {sort_by}"
        )

    return True


def validate_sort_order(
    sort_order: str
):

    if sort_order.lower() not in [
        "asc",
        "desc"
    ]:

        raise HTTPException(
            status_code=400,
            detail="Sort order must be asc or desc"
        )

    return True


def validate_pagination(
    page: int,
    limit: int
):

    if page < 1:

        raise HTTPException(
            status_code=400,
            detail="Page must be greater than 0"
        )

    if limit < 1:

        raise HTTPException(
            status_code=400,
            detail="Limit must be greater than 0"
        )

    if limit > 100:

        raise HTTPException(
            status_code=400,
            detail="Limit cannot be greater than 100"
        )

    return True