import allure
import requests

import urls


@allure.step("Отправка POST-запроса на ручку «Регистрация пользователя»")
def create_user(payload):
    return requests.post(urls.ENDPOINT_REGISTER, json=payload)


@allure.step("Отправка POST-запроса на ручку «Логин»")
def login(payload):
    return requests.post(urls.ENDPOINT_LOGIN, json=payload)


@allure.step("Отправка DELETE-запроса на ручку «Удаление пользователя»")
def delete_user(token):
    return requests.delete(urls.ENDPOINT_USER, headers={"Authorization": token})


@allure.step("Отправка GET-запроса на ручку «Список ингредиентов»")
def get_ingredients():
    return requests.get(urls.ENDPOINT_INGREDIENTS)


@allure.step("Получение идентификаторов первых двух ингредиентов")
def get_ingredient_ids():
    response = get_ingredients()
    data = response.json()["data"]
    return [item["_id"] for item in data][:2]


@allure.step("Отправка POST-запроса на ручку «Создание заказа»")
def create_order(json_payload, token=None):
    headers = {"Authorization": token} if token else {}
    return requests.post(urls.ENDPOINT_ORDERS, json=json_payload, headers=headers)
