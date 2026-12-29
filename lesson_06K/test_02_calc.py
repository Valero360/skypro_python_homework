from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://bonigarcia.dev/selenium-webdriver-java"


def test_calc():
    driver = webdriver.Chrome()
    driver.get(f"{BASE_URL}/slow-calculator.html")

    wait = WebDriverWait(driver, 50)

    delay_input = driver.find_element(By.ID, "delay")
    delay_input.clear()
    delay_input.send_keys("45")

    driver.find_element(By.XPATH, "//span[text()='7']").click()
    driver.find_element(By.XPATH, "//span[text()='+']").click()
    driver.find_element(By.XPATH, "//span[text()='8']").click()
    driver.find_element(By.XPATH, "//span[text()='=']").click()

    wait.until(EC.text_to_be_present_in_element(
        (By.CSS_SELECTOR, ".screen"), "15"
    ))

    result = driver.find_element(By.CSS_SELECTOR, ".screen")
    assert result.text == "15"

    driver.quit()
