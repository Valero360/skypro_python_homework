from selenium.webdriver.common.by import By


BASE_URL = "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"


class FormPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = BASE_URL
        self.first_name = (By.NAME, "first-name")
        self.last_name = (By.NAME, "last-name")
        self.address = (By.NAME, "address")
        self.zip_code = (By.NAME, "zip-code")
        self.city = (By.NAME, "city")
        self.country = (By.NAME, "country")
        self.email = (By.NAME, "e-mail")
        self.phone = (By.NAME, "phone")
        self.job_position = (By.NAME, "job-position")
        self.company = (By.NAME, "company")
        self.submit_button = (By.CSS_SELECTOR, "button[type='submit']")

    def open(self):
        self.driver.get(self.url)

    def fill_first_name(self, value: str):
        self.driver.find_element(*self.first_name).send_keys(value)

    def fill_last_name(self, value: str):
        self.driver.find_element(*self.last_name).send_keys(value)

    def fill_address(self, value: str):
        self.driver.find_element(*self.address).send_keys(value)

    def fill_city(self, value: str):
        self.driver.find_element(*self.city).send_keys(value)

    def fill_country(self, value: str):
        self.driver.find_element(*self.country).send_keys(value)

    def fill_email(self, value: str):
        self.driver.find_element(*self.email).send_keys(value)

    def fill_phone(self, value: str):
        self.driver.find_element(*self.phone).send_keys(value)

    def fill_job_position(self, value: str):
        self.driver.find_element(*self.job_position).send_keys(value)

    def fill_company(self, value: str):
        self.driver.find_element(*self.company).send_keys(value)

    def click_submit(self):
        self.driver.find_element(*self.submit_button).click()

    def get_field_class(self, field_id: str) -> str:
        element = self.driver.find_element(By.ID, field_id)
        return element.get_attribute("class")
