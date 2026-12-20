
import requests
import uuid

BASE_URL = "https://qa-scooter.praktikum-services.ru"


def create_test_courier():
    login = f"test_login_{uuid.uuid4().hex[:8]}"

    payload = {
        "login": login,
        "password": "123456",
        "firstName": "Ivan"
    }

    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=payload
    )

    assert response.status_code == 201

    return login


def test_courier_login_success():
    login = create_test_courier()

    response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": login,
            "password": "123456"
        }
    )

    assert response.status_code == 200
    assert "id" in response.json()


def test_courier_login_wrong_password():
    login = create_test_courier()

    response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": login,
            "password": "wrong_password"
        }
    )

    assert response.status_code == 404
    assert "message" in response.json()


def test_courier_login_without_login():
    response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "password": "123456"
        }
    )

    assert response.status_code == 400
    assert "message" in response.json()


def test_courier_login_without_password():
    login = create_test_courier()

    response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": login
        }
    )

    assert response.status_code == 400
    assert "message" in response.json()


def test_courier_login_nonexistent_user():
    response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": f"nonexistent_{uuid.uuid4().hex[:8]}",
            "password": "123456"
        }
    )

    assert response.status_code == 404
    assert "message" in response.json()
