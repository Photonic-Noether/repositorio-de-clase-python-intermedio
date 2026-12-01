from .client import ApiClient
from .endpoints import users_url

print(users_url(ApiClient()))
