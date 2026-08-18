from pages.profile_page import ProfilePage
import allure

@allure.feature("Личный кабинет")
class TestProfilePage:
    @allure.title("Переход по клику на «Личный кабинет»")
    def test_click_profile_button_open_profile_page(self, login_user):
        profile_page = ProfilePage(login_user)
        profile_page.click_account_button()

        assert profile_page.get_info_profile_page() == "В этом разделе вы можете изменить свои персональные данные"

    @allure.title("Переход в раздел «История заказов»")
    def test_click_history_orders_button_open_history_orders_page(self, login_user):
        profile_page = ProfilePage(login_user)
        profile_page.click_account_button()
        profile_page.wait_visible_profile_info()
        result = profile_page.click_history_orders_button()

        assert 'Account_link_active' in result

    @allure.title("Выход из аккаунта.")
    def test_click_logout_button_open_login_page(self, login_user):
        profile_page = ProfilePage(login_user)
        profile_page.click_account_button()
        profile_page.wait_visible_profile_info()
        profile_page.click_logout_button()

        assert profile_page.get_page_title() == "Вход"
