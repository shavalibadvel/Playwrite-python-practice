import requests
from config.settings import API_URL

class AuthClient:
    def login(self, email: str, password: str) -> dict:
        resp = requests.post(
            f"{API_URL}/users/login",
            json={"email": email, "password": password},
        )
        resp.raise_for_status()
        return resp.json()

    def get_token(self, email: str, password: str) -> str:
        return self.login(email, password)["access_token"]