import random
import string

import pytest
import requests

import urls


def generate_random_string(length=10):
    chars = string.ascii_lowercase + string.digits
    return "".join(random.choice(chars) for _ in range(length))


@pytest.fixture
def user_data():
    """Случайные данные пользователя — уникальные для каждого запуска."""
    return {
        "email": f"user_{generate_random_string()}@testmail.ru",
        "password": f"pass_{generate_random_string(8)}",
        "name": f"TestUser_{generate_random_string(6)}",
    }


@pytest.fixture
def registered_user(user_data):
    """Создаёт пользователя, возвращает (данные, access_token), удаляет после теста."""
    response = requests.post(urls.ENDPOINT_REGISTER, json=user_data)
    assert response.status_code == 200, f"Не удалось создать пользователя: {response.text}"
    token = response.json()["accessToken"]
    yield user_data, token
    # teardown: удаляем пользователя, чтобы не оставлять мусор в базе
    requests.delete(urls.ENDPOINT_USER, headers={"Authorization": token})