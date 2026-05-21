import pytest
from pages.login_page import LoginPage
from pages.search_page import SearchPage

@pytest.mark.ui
def test_search_existing_product(driver, base_url):
    LoginPage(driver).open(base_url)
    page = SearchPage(driver)
    page.search("robot")
    assert "robot dog" in page.results()
    assert "robot arm" in page.results()

@pytest.mark.ui
def test_search_no_result(driver, base_url):
    LoginPage(driver).open(base_url)
    page = SearchPage(driver)
    page.search("camera")
    assert page.results() == ["No results found"]
