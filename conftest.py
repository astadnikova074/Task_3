from selenium import webdriver
from constants import URL
import pytest
from helpers import (generation_user_data, registration_user, delete_user)
from pages.login_page import LoginPage

class WebdriverFactory:

    @staticmethod
    def get_webdriver(browser):
        if browser == 'chrome':
            return webdriver.Chrome()
        elif browser == 'firefox':
            return webdriver.Firefox()


@pytest.fixture(params= ['chrome', 'firefox'])
def driver(request):
    driver = WebdriverFactory.get_webdriver(request.param)
    driver.get(URL)
    yield driver
    driver.quit()

@pytest.fixture
def user():
    data = generation_user_data()
    response = registration_user(data)
    assert response.status_code == 200
    yield data
    token = response.json()['accessToken']
    delete_user(token)

@pytest.fixture
def login_user(driver,user):
    data = user
    login_page = LoginPage(driver)
    login_page.click_account_button()
    login_page.wait_page_title()
    login_page.input_email(data['email'])
    login_page.input_password(data['password'])
    login_page.click_login_button()
    login_page.wait_main_page_header()
    yield driver
