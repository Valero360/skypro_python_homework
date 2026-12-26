from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_ajax_content():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    wait = WebDriverWait(driver, 10)

    start_btn = driver.find_element(By.XPATH, "//button[text()='Start']")
    start_btn.click()

    wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//div[@id='finish']//h4[text()='Hello World!']")
    ))

    element = driver.find_element(By.XPATH, "//div[@id='finish']//h4")
    text = driver.execute_script("return arguments[0].textContent;", element)

    # Проверяем текст
    assert text == "Hello World!"

    assert element.is_displayed()
    assert "Hello World!" in element.text

    driver.quit()
