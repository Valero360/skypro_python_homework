from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")

    custname = driver.find_element(By.NAME, "custname")
    custname.send_keys("Иван Иванов")

    submit = driver.find_element(By.XPATH,
                                 "//button[contains(text(), 'Submit')]")
    submit.click()

    # Ждём, пока на странице появится текст с нашим именем
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.TAG_NAME, "body"), "Иван Иванов")
    )

    driver.quit()
