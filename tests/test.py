import requests

import client

api = client.ApiClient("https://zenquotes.io/api")
api.set_endpoint("quotes")
mensaje_server = requests.get("https://zenquotes.io/api/quotes").json()[0]["q"]


def test_get_info():
    resultado = api.get_info()
    assert resultado == mensaje_server
