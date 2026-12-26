from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    wait = WebDriverWait(driver, 10)

    start_btn = driver.find_element(By.CSS_SELECTOR, "#start button")
    start_btn.click()

    wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//div[@id='finish']//h4[text()='Hello World!']")
    ))

    driver.save_screenshot("dynamic_loading.png")

    element = driver.find_element(By.XPATH, "//div[@id='finish']//h4")
    assert element.text == "Hello World!"

    driver.quit()
