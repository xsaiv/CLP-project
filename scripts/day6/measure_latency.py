import csv
import statistics
import time

import requests


ENDPOINT = "https://phishguard.local/analyze/url"

TEST_URLS = [
    "https://example.com",
    "https://www.wikipedia.org",
    "https://www.google.com",
    "https://www.github.com",
    "https://www.microsoft.com",
    "https://1.1.1.1",
    "https://www.python.org",
    "https://www.cloudflare.com",
    "https://www.bbc.com",
    "https://www.apple.com"
]

OUTPUT_FILE = "evidence/week9/day6/latency_results.csv"


results = []

print("Starting PhishGuard latency test...\n")

for index, test_url in enumerate(TEST_URLS, start=1):

    start_time = time.perf_counter()

    try:

        response = requests.post(
            ENDPOINT,
            json={
                "url": test_url
            },
            verify=False,
            timeout=30
        )

        end_time = time.perf_counter()

        latency = end_time - start_time

        print(
            f"{index}. {test_url}"
        )

        print(
            f"   Status: {response.status_code}"
        )

        print(
            f"   Time: {latency:.4f} seconds"
        )

        results.append(
            {
                "url": test_url,
                "status_code": response.status_code,
                "latency_seconds": latency
            }
        )

    except Exception as error:

        print(
            f"{index}. {test_url}"
        )

        print(
            f"   ERROR: {error}"
        )


successful_times = [
    item["latency_seconds"]
    for item in results
    if item["status_code"] == 200
]


print("\n================================")
print("LATENCY SUMMARY")
print("================================")


if successful_times:

    minimum = min(
        successful_times
    )

    maximum = max(
        successful_times
    )

    average = statistics.mean(
        successful_times
    )

    median = statistics.median(
        successful_times
    )

    print(
        f"Successful requests: {len(successful_times)}"
    )

    print(
        f"Minimum latency: {minimum:.4f} seconds"
    )

    print(
        f"Maximum latency: {maximum:.4f} seconds"
    )

    print(
        f"Average latency: {average:.4f} seconds"
    )

    print(
        f"Median latency: {median:.4f} seconds"
    )

else:

    print(
        "No successful requests were recorded."
    )


with open(
    OUTPUT_FILE,
    "w",
    newline=""
) as csvfile:

    writer = csv.DictWriter(
        csvfile,
        fieldnames=[
            "url",
            "status_code",
            "latency_seconds"
        ]
    )

    writer.writeheader()

    writer.writerows(
        results
    )


print(
    f"\nResults saved to: {OUTPUT_FILE}"
)
