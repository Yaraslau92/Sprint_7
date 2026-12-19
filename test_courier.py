
import requests
import uuid

BASE_URL = "https://qa-scooter.praktikum-services.ru"


def generate_login():
    return f"test_courier_{uuid.uuid4().hex[:8]}"


def test_create_courier_success():
    payload = {
        "login": generate_login(),
        "password": "123456",
        "firstName": "Ivan"
    }

    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=payload
    )

    assert response.status_code == 201
    assert response.json() == {"ok": True}


def test_create_courier_duplicate_login():
    login = generate_login()

    payload = {
        "login": login,
        "password": "123456",
        "firstName": "Ivan"
    }

    first_response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=payload
    )

    assert first_response.status_code == 201

    second_response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=payload
    )

    assert second_response.status_code == 409
    assert "message" in second_response.json()


def test_create_courier_without_first_name():
    payload = {
        "login": generate_login(),
        "password": "123456"
    }

    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=payload
    )

    # API допускает создание курьера без firstName
    assert response.status_code == 201
    assert response.json() == {"ok": True}


def test_create_courier_without_login():
    payload = {
        "password": "123456",
        "firstName": "Ivan"
    }

    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=payload
    )

    assert response.status_code == 400
    assert "message" in response.json()


def test_create_courier_without_password():
    payload = {
        "login": generate_login(),
        "firstName": "Ivan"
    }

    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=payload
    )

    assert response.status_code == 400
    assert "message" in response.json()
