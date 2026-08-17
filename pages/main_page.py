from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import MainPageLocators
from selenium.webdriver import ActionChains
import allure

class MainPage:

    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element

    def wait_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))

    def wait_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.invisibility_of_element_located(locator))

    def click(self, locator):
        self.scroll_to_element(locator)
        element = self.wait_visible(locator)
        element.click()

    def get_text(self, locator):
        element = self.wait_visible(locator)
        return element.text

    def send_keys(self, locator, text):
        element = self.wait_visible(locator)
        element.send_keys(text)

    @allure.step('Ждем загрузку страницы')
    def wait_main_page_header(self):
        self.wait_visible(MainPageLocators.logo)

    @allure.step('Нажать на кнопку профиля')
    def click_account_button(self):
        self.click(MainPageLocators.account_button)

    @allure.step('Нажать на кнопку конструктора')
    def click_sample_button(self):
        self.click(MainPageLocators.sample_button)

    @allure.step('Получить название раздела конструктора')
    def get_sample_title(self):
        sample_title = self.get_text(MainPageLocators.sample_title)
        return sample_title

    @allure.step('Нажать на кнопку ленты заказов')
    def click_order_feed_button(self):
        self.click(MainPageLocators.order_feed_button)
        self.wait_visible(MainPageLocators.order_feed_title)

    @allure.step('Получить название раздела ленты заказов')
    def get_order_feed_title(self):
        title = self.get_text(MainPageLocators.order_feed_title)
        return title

    @allure.step('Нажать на ингредиент')
    def click_on_ingredients(self, item):
        items = self.find_elements(MainPageLocators.ingredient_items)
        items[item].click()
        self.wait_visible(MainPageLocators.ingredient_modal, 10)
        title = self.get_text(MainPageLocators.ingredient_modal_title)
        return title

    @allure.step('Закрыть карточку ингредиента')
    def close_ingredient_modal(self):
        self.click(MainPageLocators.close_modal_icon)
        return self.wait_invisible(MainPageLocators.ingredient_modal)

    @allure.step('Получить значения счетчика игредиента')
    def get_counter_ingredient(self, item):
        counters = self.find_elements(MainPageLocators.counter_ingredient_items)
        return int(counters[item].text)

    @allure.step('Добавить ингредиент')
    def add_ingredient_in_constructor(self, item):
        source = self.find_elements(MainPageLocators.ingredient_items)[item]
        target = self.find_element(MainPageLocators.constructor_area)
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    @allure.step('Нажать на кнопку создания заказа')
    def click_create_order_button(self):
        self.click(MainPageLocators.create_order_button)

    @allure.step('Ждем модальное окно о создании заказа')
    def wait_create_order_modal_success(self):
        self.wait_visible(MainPageLocators.create_order_modal)

    @allure.step('Получить текст модального окна созданного заказа')
    def get_create_order_modal_texts(self):
        return self.find_elements(MainPageLocators.create_order_modal_texts)

    @allure.step('Получить номер заказа')
    def get_number_order(self):
        locator = MainPageLocators.order_number
        WebDriverWait(self.driver, 10).until(
            lambda d: d.find_element(*locator).text not in ('', '9999')
        )
        return int(self.find_element(locator).text)

    @allure.step('Закрыть модальное окно созданного заказа')
    def close_order_modal(self):
        self.click(MainPageLocators.close_icon_order_modal)

    @allure.step('Создать заказ')
    def create_order(self):
        self.click_sample_button()
        self.add_ingredient_in_constructor(0)
        self.click_create_order_button()
        self.wait_create_order_modal_success()
        number = self.get_number_order()
        self.close_order_modal()
        return number
