import allure

from api.models.requests import LoginRequest
from api.models.responses import LoginResponse
from config import settings

class TestAuth:

    @allure.title('Успешная аутентификация пользователя')
    def test_successful_login(self, auth_api):

        with allure.step('Подготовка данных логина'):
            credentials = LoginRequest(
                email=settings.test_user_email,
                password=settings.test_user_password
            )
            allure.attach(
                str(credentials.model_dump()),
                name="Учетные данные",
                attachment_type=allure.attachment_type.JSON
            )

        with allure.step('Выполняем логин'):
            login_data  = auth_api.login(credentials)
            allure.attach(
                str(login_data.model_dump()),
                name="Ответ API",
                attachment_type=allure.attachment_type.JSON
            )

        with allure.step("Валидация ответа"):
            assert isinstance(login_data, LoginResponse)
            assert isinstance(login_data.user, LoginResponse.LoginUser)
            assert isinstance(login_data.token, LoginResponse.LoginToken)

        with allure.step("Проверка целостности данных"):
            assert login_data.user.id is not None
            assert login_data.token.access_token is not None
            assert login_data.user.email == settings.test_user_email

