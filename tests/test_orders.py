import allure
import requests

import urls


def get_ingredient_ids():
    """Справочный запрос: возвращает хеши двух ингредиентов."""
    response = requests.get(urls.ENDPOINT_INGREDIENTS)
    assert response.status_code == 200, f"Не удалось получить ингредиенты: {response.text}"
    data = response.json()["data"]
    return [item["_id"] for item in data][:2]


@allure.title("Создание заказа с авторизацией и ингредиентами")
def test_create_order_with_auth(registered_user):
    _, token = registered_user
    with allure.step("Создаю заказ с валидными ингредиентами"):
        response = requests.post(
            urls.ENDPOINT_ORDERS,
            json={"ingredients": get_ingredient_ids()},
            headers={"Authorization": token},
        )
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert "number" in body["order"]


@allure.title("Создание заказа без авторизации")
def test_create_order_without_auth():
    payload = {"ingredients": get_ingredient_ids()}
    with allure.step("Создаю заказ без токена"):
        response = requests.post(urls.ENDPOINT_ORDERS, json=payload)
    # По документации сервис должен вернуть 401.
    # Если в твоей версии сервиса заказ без авторизации создаётся (200) —
    # смени ожидание на 200 и отметь это в отчёте к диплому.
    assert response.status_code == 401
    assert response.json()["message"] == "You should be authorised"


@allure.title("Создание заказа без ингредиентов")
def test_create_order_without_ingredients(registered_user):
    _, token = registered_user
    with allure.step("Отправляю заказ с пустым списком ингредиентов"):
        response = requests.post(
            urls.ENDPOINT_ORDERS,
            json={"ingredients": []},
            headers={"Authorization": token},
        )
    assert response.status_code == 400
    assert response.json()["message"] == "Ingredient ids must be provided"


@allure.title("Создание заказа с неверным хешем ингредиента")
def test_create_order_invalid_hash(registered_user):
    _, token = registered_user
    with allure.step("Отправляю заказ с несуществующим хешем"):
        response = requests.post(
            urls.ENDPOINT_ORDERS,
            json={"ingredients": ["invalid_hash_12345"]},
            headers={"Authorization": token},
        )
    assert response.status_code == 500