import requests


class ApiClient:
    def __init__(self, url=""):
        self.base_url: str = url

    def set_endpoint(self, endpoint: str):
        self.url = f"{self.base_url}/{endpoint}"

    def get_info(self):
        try:
            respuesta = requests.get(self.url)
            if respuesta.status_code >= 400:
                raise ValueError(f"La URL tiene el error {respuesta.status_code}")
            data = respuesta.json()
            if isinstance(data, list):
                info_final = data[0]["q"]
            else:
                print("De momento no tratamos este formato!")
            return info_final
        except Exception as error:
            print(f"Error: {repr(error)}")
