from .client import ApiClient


def users_url(client: ApiClient) -> str:
    return str(client.build_url("users"))
