from pages.login_page import LoginPage
from pages.reset_password_page import ResetPasswordPage
import allure

@allure.feature("Восстановление пароля")
class TestResetPasswordPage:
    @allure.title("Переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_click_reset_password_link_open_reset_password_page(self, driver):
        login_page = LoginPage(driver)
        login_page.click_account_button()
        login_page.wait_page_title()
        login_page.click_reset_password_link()
        reset_password_page = ResetPasswordPage(driver)
        title = reset_password_page.get_page_title()
        assert title == 'Восстановление пароля'

    @allure.title("Ввод почты и клик по кнопке «Восстановить»")
    def test_click_reset_password_button_open_reset_password_page(self, driver, user):
        login_page = LoginPage(driver)
        user_data = user
        login_page.click_account_button()
        login_page.wait_page_title()
        login_page.click_reset_password_link()
        reset_password_page = ResetPasswordPage(driver)
        reset_password_page.input_email(user_data['email'])
        reset_password_page.click_reset_password_button()
        assert reset_password_page.wait_save_button()

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его.")
    def test_active_password_field(self, driver, user):
        login_page = LoginPage(driver)
        user_data = user
        login_page.click_account_button()
        login_page.wait_page_title()
        login_page.click_reset_password_link()
        reset_password_page = ResetPasswordPage(driver)
        reset_password_page.input_email(user_data['email'])
        reset_password_page.click_reset_password_button()
        reset_password_page.wait_save_button()

        assert "input_status_active" in reset_password_page.click_eye_icon_and_return_active_status()
