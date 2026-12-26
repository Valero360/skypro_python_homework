from selenium import webdriver


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.get("https://gitflic.ru/")

    cookies_user1 = [
        {"name": "SESSION",
         "value": "ZGNhZTk3MjUtN2IyMi00NDhiLTgxM2ItYmMwNjlhNGEyNTFm"},
    ]

    cookies_user2 = [
        {"name": "SESSION",
         "value": "NzhjNWU1ODktZjM5Zi00YjYxLWI0ZmMtZDMwNGQ0MGUwMTNh"},
    ]

    for cookie in cookies_user1:
        driver.add_cookie(cookie)
    driver.refresh()

    driver.get("https://gitflic.ru/user/val1o")
    url_user1 = driver.current_url
    assert "val1o" in driver.page_source  # проверка, что на странице есть имя

    driver.delete_all_cookies()

    for cookie in cookies_user2:
        driver.add_cookie(cookie)
    driver.refresh()

    driver.get("https://gitflic.ru/user/val10")
    url_user2 = driver.current_url
    assert "val10" in driver.page_source  # проверка для второго

    assert url_user1 != url_user2

    driver.quit()
