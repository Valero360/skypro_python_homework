from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalcPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = (
            "https://bonigarcia.dev/"
            "selenium-webdriver-java/slow-calculator.html"
        )
        self.delay_input = (By.ID, "delay")
        self.result = (By.CSS_SELECTOR, ".screen")

    def open(self):
        self.driver.get(self.url)

    def set_delay(self, seconds: int):
        field = self.driver.find_element(*self.delay_input)
        field.clear()
        field.send_keys(str(seconds))

    def press_button(self, label: str):
        locator = (
            By.XPATH,
            f"//span[contains(@class, 'btn') and text()='{label}']"
        )
        self.driver.find_element(*locator).click()

    def wait_for_result(self, expected: str, timeout: int = 60):
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(self.result, expected)
        )

    def get_result(self) -> str:
        return self.driver.find_element(*self.result).text
