from selenium.webdriver.support.wait import WebDriverWait
from pages.main_page import MainPage
from locators.order_feed_page_locators import OrderFeedPageLocators
import allure

class OrderFeedPage(MainPage):

    @allure.step('Получить список заказов')
    def get_order_list(self):
        elements = self.find_elements(OrderFeedPageLocators.order_items)
        return [int(i.text.split('\n')[0].replace('#', '')) for i in elements if i.text]

    @allure.step('Нажать на карточку заказа')
    def click_order_item(self, item):
        items = self.find_elements(OrderFeedPageLocators.order_items)
        items[item].click()
        self.wait_visible(OrderFeedPageLocators.order_detail_modal)
        number = self.find_element(OrderFeedPageLocators.order_number)
        return int(number.text.replace('#', ''))

    @allure.step('Получить счетчик заказов')
    def get_counter_orders(self):
        results = self.find_elements(OrderFeedPageLocators.counter)
        results = [int(i.text) for i in results]
        return results

    @allure.step('Ждем увеличение счетчика')
    def wait_counter_increase(self, index, before):
        WebDriverWait(self.driver, 15).until(
            lambda d: int(d.find_elements(*OrderFeedPageLocators.counter)[index].text) > before
        )

    @allure.step('Получить номера заказов "В работе"')
    def get_numbers_in_work(self):
        results = self.find_elements(OrderFeedPageLocators.list_in_work)
        return [int(i.text) for i in results]
