from faker import Faker

def create_fake_user():
    fake = Faker()
    password = fake.password()
    payload = {
        "email": fake.email(),
        "password": password,
        "submitPassword": password
    }
    return payload