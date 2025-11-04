import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class BasePage:

    @allure.step('Открываем браузер Firefox')
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем главную страницу: {url}')
    def open(self, url):
        self.driver.get(url)

    @allure.step('Кликаем на элемент: {locator}')
    def click(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step('Проверяем видимость элемента: {locator}')
    def is_element_visible(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False

    @allure.step('Вводим текст "{text}" в элемент: {locator}')
    def fill(self, locator, text):
        field = self.driver.find_element(*locator)
        field.clear()
        field.send_keys(text)

    @allure.step('Получаем текст элемента: {locator}')
    def get_text(self, locator):
        return self.driver.find_element(*locator).text
    
    @allure.step('Получаем список элементов: {locator}')
    def get_elements(self, locator):
        return self.driver.find_elements(*locator)
    
    @allure.step('Получаем текущий URL страницы')
    def get_current_url(self):
        return self.driver.current_url