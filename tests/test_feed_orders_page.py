from pages.order_feed_page import OrderFeedPage
import allure

@allure.feature("Проверка ленты заказов")
class TestFeedOrdersPage:
    @allure.title("Если кликнуть на заказ, откроется всплывающее окно с деталями")
    def test_click_on_order_open_modal_with_details(self, login_user):
        page = OrderFeedPage(login_user)
        page.click_order_feed_button()
        assert page.click_order_item(0) > 0

    @allure.title("Заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»")
    def test_added_order_is_found_in_feed(self,login_user):
        page = OrderFeedPage(login_user)
        number = page.create_order()
        page.click_order_feed_button()
        items = page.get_order_list()

        assert number in items

    @allure.title("При создании нового заказа счётчик Выполнено за всё время увеличивается")
    def test_add_order_increase_counter_all_orders(self, login_user):
        page = OrderFeedPage(login_user)
        page.click_order_feed_button()
        counter_before = page.get_counter_orders()
        page.create_order()
        page.click_order_feed_button()
        page.wait_counter_increase(0, counter_before[0])
        counter_after = page.get_counter_orders()

        assert counter_before[0] < counter_after[0]

    @allure.title("При создании нового заказа счётчик Выполнено за сегодня увеличивается")
    def test_add_order_increase_counter_today_orders(self, login_user):
        page = OrderFeedPage(login_user)
        page.click_order_feed_button()
        counter_before = page.get_counter_orders()
        page.create_order()
        page.click_order_feed_button()
        page.wait_counter_increase(1, counter_before[1])
        counter_after = page.get_counter_orders()

        assert counter_before[1] < counter_after[1]

    @allure.title("После оформления заказа его номер появляется в разделе В работе")
    def test_add_order_appears_in_work_section(self, login_user):
        page = OrderFeedPage(login_user)
        number = page.create_order()
        page.click_order_feed_button()
        list_in_work = page.get_numbers_in_work()

        assert number in list_in_work