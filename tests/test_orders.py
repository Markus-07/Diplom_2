import allure

import api


class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем возвращает номер заказа")
    def test_create_order_with_auth(self, registered_user):
        _, token, _ = registered_user
        ingredient_ids = api.get_ingredient_ids()

        response = api.create_order({"ingredients": ingredient_ids}, token=token)

        body = response.json()
        assert response.status_code == 200
        assert body["success"] is True
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации возвращает номер заказа")
    def test_create_order_without_auth(self):
        ingredient_ids = api.get_ingredient_ids()

        response = api.create_order({"ingredients": ingredient_ids})

        # API оформляет заказ и без авторизации — ожидаем 200 и заказ
        body = response.json()
        assert response.status_code == 200
        assert body["success"] is True
        assert "number" in body["order"]

    @allure.title("Создание заказа без ингредиентов возвращает ошибку")
    def test_create_order_without_ingredients(self, registered_user):
        _, token, _ = registered_user

        response = api.create_order({"ingredients": []}, token=token)

        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с невалидным хэшем ингредиента возвращает ошибку сервера")
    def test_create_order_invalid_hash(self, registered_user):
        _, token, _ = registered_user

        response = api.create_order({"ingredients": ["invalid_hash_12345"]}, token=token)

        assert response.status_code == 500
