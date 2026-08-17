from pages.main_page import MainPage
import allure
import pytest

@allure.feature("Основные действия")
class TestMainPage:
    @allure.title("Переход по клику на «Конструктор»")
    def test_click_sample_open_burger_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_header()
        main_page.click_sample_button()

        assert main_page.get_sample_title() == 'Соберите бургер'

    @allure.title("Переход по клику на «Лента заказов»")
    def test_click_order_feed_button_open_feed(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_header()
        main_page.click_order_feed_button()

        assert main_page.get_order_feed_title() == 'Лента заказов'

    @allure.title("Если кликнуть на ингредиент, появится всплывающее окно с деталями")
    @pytest.mark.parametrize('item', [0, 1, 2, 3])
    def test_click_item_open_ingredient_modal(self, item, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_header()
        main_page.click_sample_button()
        title = main_page.click_on_ingredients(item)

        assert title == 'Детали ингредиента'

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_click_x_icon_close_modal(self, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_header()
        main_page.click_sample_button()
        main_page.click_on_ingredients(0)

        assert main_page.close_ingredient_modal()

    @allure.title("При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента")
    @pytest.mark.parametrize('item, expected', [(0, 2), (1, 2), (2, 1), (3, 1)])
    def test_add_ingredient_counter_increase(self, item, expected, driver):
        main_page = MainPage(driver)
        main_page.wait_main_page_header()
        main_page.click_sample_button()
        main_page.add_ingredient_in_constructor(item)

        assert main_page.get_counter_ingredient(item) == expected

    @allure.title("Залогиненный пользователь может оформить заказ.")
    def test_create_order(self, login_user):
        page = MainPage(login_user)
        page.click_sample_button()
        page.add_ingredient_in_constructor(0)
        page.click_create_order_button()
        page.wait_create_order_modal_success()
        results = page.get_create_order_modal_texts()

        assert 'идентификатор заказа' in [i.text for i in results]
