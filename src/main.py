import client
import tools

url = "https://api.open-meteo.com/v1"
endpoint = "forecast"
latitud, longitud = tools.buscador_ciudades("madrid")
query_params = {
    "latitude": latitud,
    "longitude": longitud,
    "hourly": "precipitation_probability,apparent_temperature,wind_speed_10m,"
    "surface_pressure,weather_code",
    "current": "is_day,precipitation,rain,weather_code,surface_pressure",
}
_cliente = client.ApiClient(url, endpoint, query_params)

print(_cliente.data)
