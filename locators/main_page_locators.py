from selenium.webdriver.common.by import By


class MainPageLocators:
    logo = [By.CLASS_NAME, "AppHeader_header__logo__2D0X2"]
    sample_button = [By.XPATH, '//p[text() = "Конструктор"]']
    order_feed_button = [By.XPATH, '//p[text()="Лента Заказов"]']
    account_button = [By.XPATH, '//p[text()="Личный Кабинет"]']

    sample_title = [By.XPATH, "//h1[text()='Соберите бургер']"]
    ingredient_items = [By.XPATH, "//ul[@class = 'BurgerIngredients_ingredients__list__2A-mT']/a"]
    constructor_area = [By.XPATH, "//ul[@class='BurgerConstructor_basket__list__l9dp_']"]
    counter_ingredient_items = [By.XPATH, "//ul[@class = 'BurgerIngredients_ingredients__list__2A-mT']//p[@class='counter_counter__num__3nue1']"]
    ingredient_modal = [By.XPATH, "//div[@class = 'Modal_modal__contentBox__sCy8X pt-10 pb-15']"]
    ingredient_modal_title = [By.XPATH, "//h2[text() = 'Детали ингредиента']"]
    close_modal_icon = [By.XPATH, "//section[@class='Modal_modal_opened__3ISw4 Modal_modal__P3_V5']//button"]

    order_feed_title = [By.XPATH, "//h1[text()='Лента заказов']"]
    create_order_button = [By.XPATH, "//button[text()='Оформить заказ']"]
    create_order_modal = [By.XPATH, "//div[@class='Modal_modal__container__Wo2l_']"]
    create_order_modal_texts = [By.XPATH, "//div[@class='Modal_modal__container__Wo2l_']//p"]
    close_icon_order_modal = [By.XPATH, "//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']"]
    order_number = [By.XPATH, "//div[@class='Modal_modal__container__Wo2l_']//h2"]
