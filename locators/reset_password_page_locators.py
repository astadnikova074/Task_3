from selenium.webdriver.common.by import By

class ResetPasswordPageLocators:
    reset_password_title = [By.XPATH, "//div[@class='Auth_login__3hAey']/h2"]
    email_field = [By.XPATH, "//div[@class='input__container']//input[@type='text']"]

    reset_button = [By.XPATH, "//button[text()='Восстановить']"]
    save_button = [By.XPATH, "//button[text()='Сохранить']"]

    eye_icon = [By.XPATH, "//div[@class='input__container']/div/div"]
    active_password_field = [By.CSS_SELECTOR, "div.input.input_status_active"]
