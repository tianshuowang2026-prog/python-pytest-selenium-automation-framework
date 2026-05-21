from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class FeedbackPage(BasePage):
    EMAIL = (By.ID, "email")
    FEEDBACK = (By.ID, "feedback")
    SUBMIT = (By.ID, "submit-feedback")
    MESSAGE = (By.ID, "feedback-message")

    def submit(self, email, feedback):
        self.type(self.EMAIL, email)
        self.type(self.FEEDBACK, feedback)
        self.click(self.SUBMIT)

    def message(self):
        return self.text_of(self.MESSAGE)
