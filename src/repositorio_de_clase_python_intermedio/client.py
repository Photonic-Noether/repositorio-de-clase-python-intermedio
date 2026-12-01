from dataclasses import dataclass

from .config import BASE_URL, TIMEOUT_SECONDS


@dataclass
class ApiClient:
    base_url: str = BASE_URL
    timeout: int = TIMEOUT_SECONDS

    def build_url(self, path: str) -> str:
        return f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
