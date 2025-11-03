import random

import pytest
from faker import Faker

from api.client import APIClient
from api.endpoints.advertisement import AdvertisementAPI
from api.endpoints.registration import RegistrationAPI
from api.models.requests import LoginRequest, CreateAdRequest
from config import settings
from api.endpoints.authentication import AuthAPI

'''Базовая фикстура, создает экземпляр APIClient с базовым URL'''
@pytest.fixture
def client_api():
    client = APIClient(base_url=settings.base_url)
    yield client
    client.session.close()

'''Фикстура для авторизации'''
@pytest.fixture
def auth_api(client_api):
    return AuthAPI(client_api)

'''Фикстура для регистрации'''
@pytest.fixture
def registration_api(client_api):
    return RegistrationAPI(client_api)

'''Данные объявления'''
@pytest.fixture
def sample_ad_data():
    fake = Faker('ru_RU')

    cities = ['Москва', 'Санкт-Петербург', 'Новосибирск', 'Екатеринбург', 'Нижний Новгород', 'Казань']
    conditions = ['Новый', 'Б/у']
    random_city = random.choice(cities)
    random_condition = random.choice(conditions)
    random_price = random.randint(1000, 5000)


    return CreateAdRequest(
        name = fake.name(),
        description = fake.text(max_nb_chars=100),
        price = random_price,
        category = 'Садоводство',
        condition = random_condition,
        city = random_city,
        image = 'https://qa-foodgram.s3.yandex.net/7cdc2f47e546515c5ac6ad1eb79787f2.jpg'
    )

'''Фикстура возвращает авторизированного клиента'''
@pytest.fixture
def auth_api_client(client_api, auth_api):
    credentials  = LoginRequest(
        email=settings.test_user_email,
        password=settings.test_user_password
    )
    auth_api.login(credentials)
    return client_api

'''Фикстура возвращает авторизированного клиента для работы с объявлениями'''
@pytest.fixture
def authenticated_ads_api(auth_api_client):
    return AdvertisementAPI(auth_api_client)

'''Фикстура создания объявления'''
@pytest.fixture
def temporary_ad(authenticated_ads_api, sample_ad_data):
    ad_data = authenticated_ads_api.create_ad(sample_ad_data)
    yield ad_data
    #authenticated_ads_api.delete_ad(ad_data.id)

@pytest.fixture
def another_authenticated_ads_api(another_auth_user) -> AdvertisementAPI:
    return AdvertisementAPI(another_auth_user)

@pytest.fixture
def another_auth_user(client_api, auth_api):
    credentials = LoginRequest(
        email=settings.test_user_email_2,
        password=settings.test_user_password_2
    )
    auth_api.login(credentials)
    return client_api
