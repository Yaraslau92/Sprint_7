
import requests
import pytest

BASE_URL = "https://qa-scooter.praktikum-services.ru"


@pytest.mark.parametrize(
    "color",
    [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        None
    ]
)
def test_create_order(color):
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

    response = requests.post(
        f"{BASE_URL}/api/v1/orders",
        json=payload
    )

    assert response.status_code == 201
    assert "track" in response.json()
