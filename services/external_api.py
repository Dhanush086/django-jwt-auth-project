import requests
import os

API_URL = os.getenv(
    "EXTERNAL_API_URL",
    "https://jsonplaceholder.typicode.com/users"
)

def fetch_external_users():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        data = response.json()

        if not isinstance(data, list):
            return None

        if not all(
            isinstance(user, dict) and
            all(field in user for field in ['id', 'name', 'email'])
            for user in data
        ):
            return None

        return data

    except requests.exceptions.RequestException:
        return None