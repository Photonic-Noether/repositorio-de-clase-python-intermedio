class ApiClient:
    def __init__(self, url=""):
        self.base_url: str = url

    def info(self):
        print(f"Mi url es {self.base_url}")
