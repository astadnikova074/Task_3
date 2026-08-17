import requests
from faker import Faker

BASE_URL ='https://qa-stellarburgers.education-services.ru/api'

def generation_user_data():
    fake = Faker()
    email = fake.email()
    password = fake.password()
    name = fake.name()
    return {"email": email, "password": password, "name": name}

# на вход нужен email, password и name
# в ответе будет accessToken (20 мин) и refreshToken
def registration_user(data):
    return requests.post(f'{BASE_URL}/auth/register', json = data)

def delete_user(token):
    return requests.delete(f'{BASE_URL}/auth/user', headers = {"Authorization": token})
