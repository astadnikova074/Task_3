from pages.login_page import LoginPage
from locators.profile_page_locators import ProfilePageLocators
import allure

class ProfilePage(LoginPage):

    def wait_visible_profile_info(self):
        self.wait_visible(ProfilePageLocators.profile_text)

    def get_info_profile_page(self):
        return self.get_text(ProfilePageLocators.profile_text)

    @allure.step('Нажать на кнопку истории заказов')
    def click_history_orders_button(self):
        self.click(ProfilePageLocators.history_orders_button)
        field = self.find_element(ProfilePageLocators.history_orders_button)
        return field.get_attribute("class")

    @allure.step('Нажать на кнопку выхода из аккаунта')
    def click_logout_button(self):
        self.click(ProfilePageLocators.logout_button)
