import requests


class ApiClient:
    def __init__(self, url="", endpoint="", query_params={}):
        self.base_url: str = url
        _url = f"{url}/{endpoint}"
        self.url = _url
        self.data = requests.get(_url, query_params).json()
