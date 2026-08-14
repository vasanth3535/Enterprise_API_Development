import httpx


BASE_URL = "https://jsonplaceholder.typicode.com"



def get_external_post(
    post_id: int
):

    url = f"{BASE_URL}/posts/{post_id}"

    response = httpx.get(
        url,
        timeout=10
    )

    if response.status_code == 404:

        return None

    response.raise_for_status()

    data = response.json()

    return {
        "post_id": data["id"],
        "user_id": data["userId"],
        "title": data["title"],
        "body": data["body"]
    }



def get_external_posts():

    url = f"{BASE_URL}/posts"

    response = httpx.get(
        url,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    transformed_data = []

    for item in data:

        transformed_data.append(
            {
                "post_id": item["id"],
                "user_id": item["userId"],
                "title": item["title"],
                "body": item["body"]
            }
        )

    return transformed_data