import pytest

import api
import generators


@pytest.fixture
def user_data():
    """Случайные данные пользователя — уникальные для каждого запуска."""
    return generators.generate_user_data()


@pytest.fixture
def registered_user(user_data):
    """Создаёт пользователя, возвращает (user, token, response), удаляет после теста."""
    response = api.create_user(user_data)
    assert response.status_code == 200, f"Не удалось создать пользователя: {response.text}"
    token = response.json()["accessToken"]
    yield user_data, token, response
    api.delete_user(token)
