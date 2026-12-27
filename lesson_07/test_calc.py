import pytest
from selenium import webdriver
from calc_page import CalcPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_calc(driver):
    page = CalcPage(driver)
    page.open()
    page.set_delay(45)
    page.press_button("7")
    page.press_button("+")
    page.press_button("8")
    page.press_button("=")
    page.wait_for_result("15", timeout=60)
    assert page.get_result() == "15"
