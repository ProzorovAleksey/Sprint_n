import logging
from typing import Optional, Dict

import requests
from requests import Response
from requests.adapters import HTTPAdapter
from urllib3 import Retry

logging.getLogger(__name__)

'''API клиент'''
class APIClient:

    '''Инициализация API клиента'''
    def __init__(self, base_url: str, timeout: int = 30):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()

        # Настройка повторных попыток
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries = retry_strategy)
        self.session.mount('https://', adapter)

        # Общие заголовки
        self.session.headers.update({
            'Content-Type': 'application/json'
        })

        self.token:Optional[str] = None

    '''Установка токена авторизации'''
    def set_auth_token(self, token: str):
        self.token = token
        self.session.headers.update({
            'Authorization': f'Bearer {self.token}'
        })

    '''Базовый метод выполнения запросов'''
    def _request(self, method: str, endpoint: str, **kwargs) -> Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        # Логирование запроса
        logging.info(f"Создание{method.upper()} запроса на {url}")

        # Выполнение созданного запроса
        response = self.session.request(method = method, url = url, timeout = self.timeout, **kwargs)

        # Логируем ответ
        logging.info(f"Статус ответа {response.status_code}")

        return response

    '''Метод GET(Не используется в данных тестах)'''
    def get(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> Response:
        return self._request('GET', endpoint, params=params, **kwargs)

    '''Метод POST'''
    def post(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> Response:
        return self._request('POST', endpoint, params=params, **kwargs)

    '''Метод PUT(Не используется в данных тестах)'''
    def put(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> Response:
        return self._request('PUT', endpoint, params=params, **kwargs)

    '''Метод PATCH'''
    def patch(self, endpoint: str, params: dict = None, **kwargs) -> Response:
        return self._request('PATCH', endpoint, params=params, **kwargs)

    '''Метод DELETE'''
    def delete(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> Response:
        return self._request('DELETE', endpoint, params=params, **kwargs)
