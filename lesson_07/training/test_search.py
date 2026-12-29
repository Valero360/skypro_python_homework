import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from main_page import GoogleMainPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_search(driver):
    page = GoogleMainPage(driver)
    page.open()

    page.search_for("Skypro")

    if (
        "sorry" in driver.current_url
        or driver.find_elements(By.ID, "captcha-form")
    ):
        pytest.skip("Google показал капчу — тест пропущен")

    results = page.get_search_results()
    assert results.is_displayed()
