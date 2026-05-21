import pytest
from pages.login_page import LoginPage
from pages.feedback_page import FeedbackPage

@pytest.mark.ui
@pytest.mark.parametrize("email, feedback, expected", [
    ("user@example.com", "This product is useful.", "Feedback submitted"),
    ("invalid-email", "This product is useful.", "Please enter a valid email"),
    ("user@example.com", "bad", "Feedback is too short"),
])
def test_feedback_form(driver, base_url, email, feedback, expected):
    LoginPage(driver).open(base_url)
    page = FeedbackPage(driver)
    page.submit(email, feedback)
    assert page.message() == expected
