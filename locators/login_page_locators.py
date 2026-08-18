from selenium.webdriver.common.by import By


class LoginPageLocators:
    login_title = [By.XPATH, "//div[@class='Auth_login__3hAey']/h2"]
    email_field = [By.XPATH, "//div[@class='input__container']//input[@type='text']"]
    password_field = [By.XPATH, "//div[@class='input__container']//input[@type='password']"]

    login_button = [By.XPATH, "//button[text()='Войти']"]
    reset_password_link = [By.XPATH, "//a[@class='Auth_link__1fOlj' and text()='Восстановить пароль']"]
