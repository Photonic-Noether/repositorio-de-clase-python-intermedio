import client

url = "https://api.open-meteo.com/v1"
endpoint = "forecast"
query_params = {"latitude": 52.52, "longitude": 13.41}
_cliente = client.ApiClient(url, endpoint, query_params)

print(_cliente.data)
