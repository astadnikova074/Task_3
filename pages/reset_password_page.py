from pages.main_page import MainPage
from locators.reset_password_page_locators import ResetPasswordPageLocators
import allure

class ResetPasswordPage(MainPage):

    @allure.step('Получить название раздела')
    def get_page_title(self):
        return self.get_text(ResetPasswordPageLocators.reset_password_title)

    @allure.step('Заполнить поле "email"')
    def input_email(self, email):
        self.send_keys(ResetPasswordPageLocators.email_field, email)

    @allure.step('Нажать на кнопку восстановления пароля')
    def click_reset_password_button(self):
        self.click(ResetPasswordPageLocators.reset_button)

    @allure.step('Ждем появление кнопки сохранения')
    def wait_save_button(self):
        return self.wait_visible(ResetPasswordPageLocators.save_button)

    @allure.step('Нажать на иконку показать/скрыть пароль')
    def click_eye_icon_and_return_active_status(self):
        self.click(ResetPasswordPageLocators.eye_icon)
        self.wait_visible(ResetPasswordPageLocators.active_password_field)
        field = self.find_element(ResetPasswordPageLocators.active_password_field)
        return field.get_attribute("class")
