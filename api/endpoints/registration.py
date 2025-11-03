from api.client import APIClient
from api.models.requests import RegUserRequest
from api.models.responses import RegUserResponse

class RegistrationAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def registration_user(self, create_fake_user: RegUserRequest) -> RegUserResponse:
        response = self.client.post('api/signup', json=create_fake_user.model_dump())
        response.raise_for_status()

        token_data = RegUserResponse(**response.json())
        self.client.set_auth_token(token_data.access_token.access_token)
        return token_data
