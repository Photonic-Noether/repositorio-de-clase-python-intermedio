from typing import Any

import requests


class ApiClient:
    def __init__(
        self, url: str, endpoint: str, query_params: dict[str, Any] | None = None
    ) -> None:
        self.base_url: str = url
        _url = f"{url}/{endpoint}"
        self.url = _url
        respuesta = requests.get(_url, query_params)
        self.data = respuesta.json()
        self.status = respuesta.status_code
