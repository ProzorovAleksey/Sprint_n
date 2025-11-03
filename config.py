from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    base_url: str = "https://qa-desk.stand.praktikum-services.ru/"
    timeout: int = 30
    test_user_email: str = "blabla@bla.ru"
    test_user_password: str = "blabla123blabla"
    test_user_email_2: str = "another_userbla@example.com"
    test_user_password_2: str = "another_password"

settings = Settings()