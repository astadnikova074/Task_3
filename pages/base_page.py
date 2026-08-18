from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver import ActionChains

class BasePage:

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

    def wait_for(self,timeout,condition):
        return WebDriverWait(self.driver, timeout).until(condition)

    def drag_and_drop(self,source, target):
        ActionChains(self.driver).drag_and_drop(source, target).perform()
        