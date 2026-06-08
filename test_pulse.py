import os

import requests


url = os.getenv(
    "PULSE_API_URL",
    "http://localhost:8069/api/hospital/vitals/update",
)

api_key = os.getenv("PULSE_API_KEY")

if not api_key:
    raise RuntimeError(
        "PULSE_API_KEY environment variable is not configured."
    )

headers = {
    "Content-Type": "application/json",
    "X-API-Key": api_key,
}

payload = {
    "ticket_id": 3,
    "heart_rate": 155,
}

try:
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=10,
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

except requests.RequestException as error:
    print("Request failed:", error)