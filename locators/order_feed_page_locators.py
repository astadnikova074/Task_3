from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    feed_title = [By.XPATH, "//h1"]
    order_items = [By.XPATH, "//ul[@class='OrderFeed_list__OLh59']/li"]
    order_detail_modal = [By.XPATH, "//section[@class='Modal_modal_opened__3ISw4 Modal_modal__P3_V5']/div[@class='Modal_modal__container__Wo2l_']"]
    order_number = [By.XPATH, "//p[@class='text text_type_digits-default mb-10 mt-5']"]

    counter = [By.XPATH, "//p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']"]
    list_in_work = [By.XPATH, "//ul[@class='OrderFeed_orderList__cBvyi']/li"]