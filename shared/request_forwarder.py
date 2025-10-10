import requests

class RequestForwarder:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def forward(self, endpoint: str, payload: dict, timeout: int = 60):
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        response = requests.post(url, json=payload, timeout=timeout)
        return response
