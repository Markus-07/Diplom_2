import allure
import requests

import urls


@allure.title("Вход под существующим пользователем")
def test_login_existing_user(registered_user):
    user, _ = registered_user
    with allure.step("Логинюсь под созданным пользователем"):
        response = requests.post(
            urls.ENDPOINT_LOGIN,
            json={"email": user["email"], "password": user["password"]},
        )
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert "accessToken" in body


@allure.title("Вход с неверным логином и паролем")
def test_login_wrong_credentials():
    with allure.step("Логинюсь несуществующими данными"):
        response = requests.post(
            urls.ENDPOINT_LOGIN,
            json={"email": "nonexistent_user_54321@test.ru", "password": "wrong_password"},
        )
    assert response.status_code == 401
    assert response.json()["message"] == "email or password are incorrect"