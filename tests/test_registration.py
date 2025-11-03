import allure
import pytest
import requests

import helpers
from api.models.requests import RegUserRequest
from api.models.responses import RegUserResponse, RegInvalidUserResponse
from config import settings


class TestRegistrationUser:
    @allure.title('Успешная регистрация пользователя')
    def test_registration_user_successful(self, registration_api):

        fake_user_data = helpers.create_fake_user()

        with allure.step('Подготовка данных для регистрации'):
            credentials = RegUserRequest(
                email=fake_user_data['email'],
                password=fake_user_data['password'],
                submitPassword=fake_user_data['submitPassword']
            )
            allure.attach(
                str(credentials.model_dump()),
                name= "Данные для регистрации",
                attachment_type=allure.attachment_type.JSON
            )

        with allure.step('Выполняем регистрацию'):
            reg_data = registration_api.registration_user(credentials)
            allure.attach(
                str(reg_data.model_dump()),
                name='Ответ API',
                attachment_type=allure.attachment_type.JSON
            )

        with allure.step('Валидация ответа по регистрации'):
            assert isinstance(reg_data, RegUserResponse)
            assert isinstance(reg_data.user, RegUserResponse.RegUser)
            assert isinstance(reg_data.access_token, RegUserResponse.TokenRegResponse)

        with allure.step("Проверка целостности данных"):
            assert  reg_data.user.id is not None
            assert reg_data.access_token is not None
            assert reg_data.user.email == fake_user_data['email']

    @allure.title('Попытка зарегистрировать ранее созданного пользователя')
    def test_re_registration_user(self, registration_api):

        with allure.step('Подготовка данных для регистрации'):
            credentials = RegUserRequest(
                email=settings.test_user_email,
                password=settings.test_user_password,
                submitPassword=settings.test_user_password
            )
            allure.attach(
                str(credentials.model_dump()),
                name= "Данные для регистрации",
                attachment_type=allure.attachment_type.JSON
            )

        with allure.step('Выполняем регистрацию с данными уже зарегистрированного пользователя'):
            with pytest.raises(requests.HTTPError) as exc_info:
                registration_api.registration_user(credentials)

            with allure.step('Проверяем статус код'):
                response = exc_info.value.response
                assert response.status_code == 400

            with allure.step('Проверяем тело ответа с ошибкой'):
                error_data = response.json()
                allure.attach(
                    str(error_data),
                    name='Тело ответа с ошибкой',
                    attachment_type=allure.attachment_type.JSON
                )
            if hasattr(RegInvalidUserResponse, '__name__'):
                error_response = RegInvalidUserResponse(**error_data)
                assert isinstance(
                    error_response, RegInvalidUserResponse
                )



