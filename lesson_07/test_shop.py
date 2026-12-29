import pytest
from selenium import webdriver
from login_page import LoginPage
from main_page import MainPage
from cart_page import CartPage
from checkout_page import CheckoutPage


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


def test_shop(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    main = MainPage(driver)
    main.add_backpack()
    main.add_bolt_tshirt()
    main.add_onesie()
    main.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_form("Иван", "Петров", "123456")
    total = checkout.get_total()

    assert total == "$58.29"
