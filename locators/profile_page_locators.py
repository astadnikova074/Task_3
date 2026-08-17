from selenium.webdriver.common.by import By

class ProfilePageLocators:
    profile_text = [By.XPATH, "//nav[@class='Account_nav__Lgali']/p"]
    history_orders_button = [By.XPATH, '//a[text()="История заказов"]']
    history_orders_items = [By.XPATH, "//div[@class='OrderHistory_orderHistory__qy1VB']/ul"]
    logout_button = [By.XPATH, "//button[text()='Выход']"]
