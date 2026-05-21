import pytest
import requests

@pytest.mark.api
def test_api_health(api_base_url):
    response = requests.get(f"{api_base_url}/api/health", timeout=5)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

@pytest.mark.api
def test_api_search_products(api_base_url):
    response = requests.get(f"{api_base_url}/api/products", params={"keyword": "robot"}, timeout=5)
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 2
    assert "robot dog" in body["items"]
    assert "robot arm" in body["items"]

@pytest.mark.api
def test_api_search_no_result(api_base_url):
    response = requests.get(f"{api_base_url}/api/products", params={"keyword": "camera"}, timeout=5)
    assert response.status_code == 200
    assert response.json() == {"count": 0, "items": []}
