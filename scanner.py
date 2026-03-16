import requests
from urllib.parse import urlparse

def scan_website(url):
    result = {
        "https": False,
        "headers": {},
        "status": "unknown"
    }

    try:
        response = requests.get(url, timeout=5)
        result["status"] = response.status_code
        result["headers"] = dict(response.headers)
        result["https"] = urlparse(url).scheme == "https"
    except Exception as e:
        result["error"] = str(e)

    return result
