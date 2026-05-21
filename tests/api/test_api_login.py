import pytest
import requests

@pytest.mark.api
def test_api_login_success(api_base_url):
    response = requests.post(
        f"{api_base_url}/api/login",
        json={"username": "student", "password": "Password123"},
        timeout=5,
    )
    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "Login successful"
    assert body["token"] == "demo-token"

@pytest.mark.api
def test_api_login_invalid_password(api_base_url):
    response = requests.post(
        f"{api_base_url}/api/login",
        json={"username": "student", "password": "wrongpass"},
        timeout=5,
    )
    assert response.status_code == 401
    assert response.json()["message"] == "Invalid username or password"
