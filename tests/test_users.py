import allure
import pytest
import requests

import urls


@allure.title("Создание уникального пользователя: успех")
def test_create_unique_user(user_data):
    with allure.step("Регистрирую нового пользователя"):
        response = requests.post(urls.ENDPOINT_REGISTER, json=user_data)
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert body["user"]["email"] == user_data["email"]
    # cleanup: удаляем пользователя после проверки
    token = body["accessToken"]
    requests.delete(urls.ENDPOINT_USER, headers={"Authorization": token})


@allure.title("Создание пользователя, который уже зарегистрирован")
def test_create_existing_user(registered_user):
    user, _ = registered_user
    with allure.step("Повторно регистрирую того же пользователя"):
        response = requests.post(urls.ENDPOINT_REGISTER, json=user)
    assert response.status_code == 403
    assert response.json()["message"] == "User already exists"


@allure.title("Создание пользователя без одного из обязательных полей")
@pytest.mark.parametrize("missing_field", ["email", "password", "name"])
def test_create_user_missing_field(user_data, missing_field):
    payload = dict(user_data)
    payload.pop(missing_field)
    with allure.step(f"Регистрирую пользователя без поля {missing_field}"):
        response = requests.post(urls.ENDPOINT_REGISTER, json=payload)
    assert response.status_code == 403
    assert response.json()["message"] == "Email, password and name are required fields"