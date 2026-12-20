import requests
import pytest

from urls import ORDERS_URL


@pytest.mark.parametrize(
    "order_data",
    [
        {"color": ["BLACK"]},
        {"color": ["GREY"]},
        {"color": ["BLACK", "GREY"]},
        {}
    ]
)
def test_create_order(order_data):
    payload = {
        "firstName": "Ivan",
        "lastName": "Ivanov",
        "address": "Москва, улица Пушкина, дом 1",
        "metroStation": "Бульвар Рокоссовского",
        "phone": "+7 800 555 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-12-20",
        "comment": "Тестовый заказ",
        **order_data
    }

    response = requests.post(
        ORDERS_URL,
        json=payload
    )

    assert response.status_code == 201
    assert "track" in response.json()