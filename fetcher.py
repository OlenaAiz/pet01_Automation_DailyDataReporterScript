import requests

API_URL = "https://api.exchangerate.host/latest"

def fetch_rates():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"API error: {e}")
        return None
