import pytest
from pages.login_page import LoginPage

@pytest.mark.ui
def test_login_success(driver, base_url, users):
    page = LoginPage(driver)
    page.open(base_url)
    page.login(**users["valid_user"])
    assert page.message() == "Login successful"

@pytest.mark.ui
@pytest.mark.parametrize("case, expected", [
    ("invalid_user", "Invalid username or password"),
    ("empty_user", "Username and password are required"),
])
def test_login_failure_cases(driver, base_url, users, case, expected):
    page = LoginPage(driver)
    page.open(base_url)
    page.login(**users[case])
    assert page.message() == expected
