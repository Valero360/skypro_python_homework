from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class GoogleMainPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.google.com/"
        self.search_input = (By.NAME, "q")
        self.results_container = (By.ID, "search")
        self.cookie_accept = (
            By.XPATH,
            "//div[text()='Accept all' or text()='Принять все']"
        )

    def open(self):
        self.driver.get(self.url)
        try:
            WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(self.cookie_accept)
            ).click()
        except TimeoutException:
            pass

    def search_for(self, query: str):
        search_field = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.search_input)
        )
        search_field.send_keys(query)
        search_field.submit()

    def get_search_results(self):
        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.results_container)
        )
        return self.driver.find_element(*self.results_container)
