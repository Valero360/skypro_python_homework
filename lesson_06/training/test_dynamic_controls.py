from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_controls():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")

    wait = WebDriverWait(driver, 10)

    remove_btn = driver.find_element(By.XPATH, "//button[text()='Remove']")
    remove_btn.click()

    wait.until(EC.text_to_be_present_in_element(
        (By.ID, "message"), "It's gone!"
    ))

    enable_btn = driver.find_element(By.XPATH, "//button[text()='Enable']")
    enable_btn.click()

    wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='text']")))

    input_field = driver.find_element(By.XPATH, "//input[@type='text']")
    assert input_field.is_enabled()

    driver.quit()
