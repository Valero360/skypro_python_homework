import pytest
from selenium import webdriver
from FormPage import FormPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_form_page_obj(driver):
    page = FormPage(driver)
    page.open()

    page.fill_first_name("Иван")
    page.fill_last_name("Петров")
    page.fill_address("Ленина, 55/3")
    page.fill_email("test@skypro.com")
    page.fill_phone("+7985899998787")
    page.fill_city("Москва")
    page.fill_country("Россия")
    page.fill_job_position("QA")
    page.fill_company("Skypro")

    page.click_submit()

    zip_class = page.get_field_class("zip-code")
    assert "alert-danger" in zip_class

    for field_id in [
        "first-name",
        "last-name",
        "address",
        "city",
        "country",
        "e-mail",
        "phone",
        "job-position",
        "company",
    ]:
        field_class = page.get_field_class(field_id)
        assert "alert-success" in field_class
