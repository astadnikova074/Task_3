from pages.main_page import MainPage
from locators.login_page_locators import LoginPageLocators
import allure

class LoginPage(MainPage):

    @allure.step('Ожидаение загрузки заголовка страницы')
    def wait_page_title(self):
        return self.wait_visible(LoginPageLocators.login_title)

    @allure.step('Получить текст заголовка страницы')
    def get_page_title(self):
        return self.get_text(LoginPageLocators.login_title)

    @allure.step('Заполнить поле "email"')
    def input_email(self, email):
        self.send_keys(LoginPageLocators.email_field, email)

    @allure.step('Заполнить поле "password"')
    def input_password(self, password):
        self.send_keys(LoginPageLocators.password_field, password)

    @allure.step('Нажать на кнопку авторизации')
    def click_login_button(self):
        self.click(LoginPageLocators.login_button)

    @allure.step('Нажать на кнопку восстановления пароля')
    def click_reset_password_link(self):
        self.click(LoginPageLocators.reset_password_link)
