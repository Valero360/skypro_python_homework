from selenium import webdriver
from selenium.webdriver.common.by import By


def test_form_interaction():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")

    custname = driver.find_element(By.NAME, "custname")
    custname.send_keys("Иван Иванов")

    submit = driver.find_element(By.XPATH,
                                 "//button[contains(text(), 'Submit')]")
    submit.click()

    driver.quit()
