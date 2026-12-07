import allure

import api


@allure.title("Вход под существующим пользователем")
class TestLoginUser:

    def test_login_existing_user(self, registered_user):
        user, _, _ = registered_user

        response = api.login({"email": user["email"], "password": user["password"]})

        body = response.json()
        assert response.status_code == 200
        assert body["success"] is True
        assert "accessToken" in body

    def test_login_wrong_credentials(self):
        response = api.login(
            {"email": "nonexistent_user_54321@test.ru", "password": "wrong_password"}
        )

        assert response.status_code == 401
        assert response.json()["message"] == "email or password are incorrect"
