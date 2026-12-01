import json
import pathlib

import client

#  https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m

params = {"latitude": 52.52, "longitude": 13.41}
mock_path = pathlib.Path("tests\\mock.json").resolve()
c = client.ApiClient("https://api.open-meteo.com/v1", "forecast", params)


def test_cliente():
    with open(mock_path) as json_test:
        data_json_test = json.load(json_test)
    del c.data["generationtime_ms"]
    assert c.data == data_json_test
