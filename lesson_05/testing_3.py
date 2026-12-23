from selenium import webdriver
from selenium.webdriver.common.by import By


def test_element_state():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/radio-button")

    # Находим радиокнопку "Yes"
    yes_radio = driver.find_element(By.XPATH,
                                    "//label[contains(text(), 'Yes')]")

    # 1. Проверяем, что она отображается
    assert yes_radio.is_displayed(), "Радиокнопка Yes не отображается"

    # 2. Проверяем, что она доступна для клика
    assert yes_radio.is_enabled(), "Радиокнопка Yes недоступна для клика"

    driver.quit()
