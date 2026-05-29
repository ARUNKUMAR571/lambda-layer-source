import requests


def get_status(url: str):
    response = requests.get(url, timeout=10)
    return response.status_code