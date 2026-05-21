from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SearchPage(BasePage):
    SEARCH_BOX = (By.ID, "search-box")
    SEARCH_BUTTON = (By.ID, "search-button")
    RESULTS = (By.CSS_SELECTOR, "#results li")

    def search(self, keyword):
        self.type(self.SEARCH_BOX, keyword)
        self.click(self.SEARCH_BUTTON)

    def results(self):
        return [element.text for element in self.driver.find_elements(*self.RESULTS)]
