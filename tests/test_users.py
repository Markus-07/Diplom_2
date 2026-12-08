import allure
import pytest

import api


class TestCreateUser:

    @allure.title("Создание уникального пользователя возвращает данные пользователя")
    def test_create_unique_user(self, registered_user):
        user, _, response = registered_user

        body = response.json()
        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == user["email"]

    @allure.title("Создание пользователя с занятой почтой возвращает ошибку")
    def test_create_existing_user(self, registered_user):
        user, _, _ = registered_user

        response = api.create_user(user)

        assert response.status_code == 403
        assert response.json()["message"] == "User already exists"

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    @allure.title("Создание пользователя без обязательного поля возвращает ошибку")
    def test_create_user_missing_field(self, user_data, missing_field):
        payload = dict(user_data)
        payload.pop(missing_field)

        response = api.create_user(payload)

        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"
