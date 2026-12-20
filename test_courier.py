import requests

from helpers import generate_login
from urls import CREATE_COURIER_URL


class TestCourier:

    def test_create_courier_success(self, courier):
        payload = {
            "login": generate_login(),
            "password": "123456",
            "firstName": "Ivan"
        }

        response = courier(payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    def test_create_courier_duplicate_login(self, courier):
        payload = {
            "login": generate_login(),
            "password": "123456",
            "firstName": "Ivan"
        }

        first_response = courier(payload)
        assert first_response.status_code == 201

        second_response = courier(payload)

        assert second_response.status_code == 409
        assert second_response.json()["message"] == (
            "Этот логин уже используется. Попробуйте другой."
        )

    def test_create_courier_without_first_name(self, courier):
        payload = {
            "login": generate_login(),
            "password": "123456"
        }

        response = courier(payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    def test_create_courier_without_login(self):
        payload = {
            "password": "123456",
            "firstName": "Ivan"
        }

        response = requests.post(
            CREATE_COURIER_URL,
            json=payload
        )

        assert response.status_code == 400
        assert response.json()["message"] == (
            "Недостаточно данных для создания учетной записи"
        )

    def test_create_courier_without_password(self):
        payload = {
            "login": generate_login(),
            "firstName": "Ivan"
        }

        response = requests.post(
            CREATE_COURIER_URL,
            json=payload
        )

        assert response.status_code == 400
        assert response.json()["message"] == (
            "Недостаточно данных для создания учетной записи"
        )