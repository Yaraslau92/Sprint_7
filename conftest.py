import pytest
import requests

from urls import CREATE_COURIER_URL, LOGIN_COURIER_URL, DELETE_COURIER_URL


@pytest.fixture
def courier():
    courier_ids = []

    def create_courier(payload):
        response = requests.post(
            CREATE_COURIER_URL,
            json=payload
        )

        if response.status_code == 201:
            login_response = requests.post(
                LOGIN_COURIER_URL,
                json={
                    "login": payload["login"],
                    "password": payload["password"]
                }
            )

            if login_response.status_code == 200:
                courier_ids.append(login_response.json()["id"])

        return response

    yield create_courier

    for courier_id in courier_ids:
        requests.delete(f"{DELETE_COURIER_URL}/{courier_id}")