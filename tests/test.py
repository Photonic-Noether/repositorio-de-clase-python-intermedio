import json
import pathlib

import client
import tools

params = {
    "latitude": 52.52,
    "longitude": 13.41,
    "hourly": "precipitation_probability,apparent_temperature,wind_speed_10m,"
    "surface_pressure,weather_code",
    "current": "is_day,precipitation,rain,weather_code,surface_pressure",
}
mock_path = pathlib.Path("tests\\mock.json").resolve()
c = client.ApiClient("https://api.open-meteo.com/v1", "forecast", params)
with open(mock_path, "w") as mock_json:
    json.dump(c.data, mock_json)


def test_cliente() -> None:
    with open(mock_path) as json_test:
        data_json_test = json.load(json_test)
    assert c.data == data_json_test


def test_madrid() -> None:
    latitud, longitud = tools.buscador_ciudades("madrid")
    params["latitude"] = latitud
    params["longitude"] = longitud
    c_madrid = client.ApiClient("https://api.open-meteo.com/v1", "forecast", params)
    assert c_madrid.status == 200
    assert c.data["current"]["time"] == c_madrid.data["current"]["time"]
