import requests
from config import Config

BASE_URL = f"{Config.SUPABASE_URL}/rest/v1"
HEADERS = {
    "apikey": Config.SUPABASE_KEY,
    "Authorization": f"Bearer {Config.SUPABASE_KEY}",
    "Content-Type": "application/json"
}

def select(table, filters=None):
    url = f"{BASE_URL}/{table}"

    if filters:
        params = filters
        response = requests.get(
            url,
            headers=HEADERS,
            params=params,
            verify=False
        )
    else:
        response = requests.get(
            url,
            headers=HEADERS,
            verify=False
        )

    return response.json()


def insert(table, data):
    url = f"{BASE_URL}/{table}"
    response = requests.post(
        url,
        json=data,
        headers=HEADERS,
        verify=False
    )
    return response.json()
