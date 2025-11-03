from api.client import APIClient
from api.models.requests import LoginRequest
from api.models.responses import LoginResponse


class AuthAPI:
    def __init__(self, client:APIClient):
        self.client = client

    def login(self, credentials: LoginRequest) -> LoginResponse:
        response = self.client.post('api/signin', json=credentials.model_dump())
        response.raise_for_status()

        token_data = LoginResponse(**response.json())
        self.client.set_auth_token(token_data.token.access_token)
        return token_data
