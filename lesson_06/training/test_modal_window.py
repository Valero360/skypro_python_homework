from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_modal_window():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/entry_ad")

    wait = WebDriverWait(driver, 10)

    modal = wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "modal")
    ))

    assert "this is a modal window" in modal.text.lower()

    close_btn = modal.find_element(By.XPATH, "//p[text()='Close']")
    close_btn.click()

    wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "modal")))

    content = driver.find_element(By.ID, "content")
    assert content.is_displayed()

    driver.quit()
