import time

import requests

from concurrent.futures import ThreadPoolExecutor


# ==================================================
# SETTINGS
# ==================================================

API_URL = "http://127.0.0.1:8000/api/v1/customers"

TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhZG1pbiIsImV4cCI6MTc4NjY4ODIyOX0._9KlVwmZQfSiANRzWL4TX7kOzViYBCe61YVD8tZ6Zjk"

TOTAL_REQUESTS = 50

CONCURRENT_USERS = 10


# ==================================================
# SEND ONE REQUEST
# ==================================================

def send_request(request_number):

    start_time = time.time()

    try:

        response = requests.get(
            API_URL,
            headers={
                "Authorization": f"Bearer {TOKEN}"
            },
            timeout=10
        )

        end_time = time.time()

        response_time = (
            end_time - start_time
        )

        return {
            "request": request_number,
            "status_code": response.status_code,
            "response_time": response_time,
            "success": response.status_code == 200,
            "error": None
        }

    except Exception as error:

        end_time = time.time()

        response_time = (
            end_time - start_time
        )

        return {
            "request": request_number,
            "status_code": 0,
            "response_time": response_time,
            "success": False,
            "error": str(error)
        }


# ==================================================
# PERFORMANCE TEST
# ==================================================

def run_performance_test():

    print("")
    print("==========================================")
    print("API PERFORMANCE TEST")
    print("==========================================")

    print(
        f"API URL          : {API_URL}"
    )

    print(
        f"Total Requests   : {TOTAL_REQUESTS}"
    )

    print(
        f"Concurrent Users : {CONCURRENT_USERS}"
    )

    print("")
    print("Starting performance test...")
    print("")

    test_start = time.time()

    results = []

    with ThreadPoolExecutor(
        max_workers=CONCURRENT_USERS
    ) as executor:

        futures = []

        for request_number in range(
            1,
            TOTAL_REQUESTS + 1
        ):

            futures.append(
                executor.submit(
                    send_request,
                    request_number
                )
            )

        for future in futures:

            result = future.result()

            results.append(
                result
            )

            if result["status_code"] == 0:

                print(
                    f"Request {result['request']:02d} | "
                    f"Status: CONNECTION ERROR | "
                    f"Time: {result['response_time']:.3f}s"
                )

                print(
                    f"              Error: {result['error']}"
                )

            else:

                print(
                    f"Request {result['request']:02d} | "
                    f"Status: {result['status_code']} | "
                    f"Time: {result['response_time']:.3f}s"
                )

    test_end = time.time()

    total_time = (
        test_end - test_start
    )

    # ==================================================
    # CALCULATE RESULTS
    # ==================================================

    successful_requests = sum(
        1
        for result in results
        if result["success"]
    )

    failed_requests = (
        TOTAL_REQUESTS
        - successful_requests
    )

    response_times = [
        result["response_time"]
        for result in results
    ]

    average_response_time = (
        sum(response_times)
        / len(response_times)
    )

    fastest_response = min(
        response_times
    )

    slowest_response = max(
        response_times
    )

    requests_per_second = (
        TOTAL_REQUESTS
        / total_time
    )

    # ==================================================
    # PERFORMANCE REPORT
    # ==================================================

    print("")
    print("==========================================")
    print("PERFORMANCE TEST RESULT")
    print("==========================================")

    print(
        f"Total Requests       : {TOTAL_REQUESTS}"
    )

    print(
        f"Successful Requests  : {successful_requests}"
    )

    print(
        f"Failed Requests      : {failed_requests}"
    )

    print(
        f"Total Test Time      : {total_time:.3f}s"
    )

    print(
        f"Average Response     : "
        f"{average_response_time:.3f}s"
    )

    print(
        f"Fastest Response     : "
        f"{fastest_response:.3f}s"
    )

    print(
        f"Slowest Response     : "
        f"{slowest_response:.3f}s"
    )

    print(
        f"Requests Per Second  : "
        f"{requests_per_second:.2f}"
    )

    print("")

    if failed_requests > 0:

        print(
            "Performance Status   : NEEDS IMPROVEMENT"
        )

    elif average_response_time < 2:

        print(
            "Performance Status   : GOOD"
        )

    elif average_response_time < 5:

        print(
            "Performance Status   : ACCEPTABLE"
        )

    else:

        print(
            "Performance Status   : BOTTLENECK DETECTED"
        )

    print("==========================================")
    print("")


if __name__ == "__main__":

    run_performance_test()