
import requests

BASE_URL = "https://qa-scooter.praktikum-services.ru"


def create_order(color=None):
    payload = {
        "firstName": "Ivan",
        "lastName": "Ivanov",
        "address": "Москва, улица Пушкина, дом 1",
        "metroStation": "Бульвар Рокоссовского",
        "phone": "+7 800 555 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-12-20",
        "comment": "Тестовый заказ"
    }

    if color is not None:
        payload["color"] = color

    return requests.post(
        f"{BASE_URL}/api/v1/orders",
        json=payload
    )


def test_create_order_black():
    response = create_order(["BLACK"])

    assert response.status_code == 201
    assert "track" in response.json()


def test_create_order_grey():
    response = create_order(["GREY"])

    assert response.status_code == 201
    assert "track" in response.json()


def test_create_order_black_and_grey():
    response = create_order(["BLACK", "GREY"])

    assert response.status_code == 201
    assert "track" in response.json()


def test_create_order_without_color():
    response = create_order()

    assert response.status_code == 201
    assert "track" in response.json()
