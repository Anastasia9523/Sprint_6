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
    
    @allure.step("Ожидаем появления новой вкладки браузера")
    def wait_for_new_tab_to_open(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(lambda d: len(d.window_handles) > 1)

    @allure.step("Ожидаем, пока URL будет содержать текст: {text}")
    def wait_for_url_contains(self, text, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    @allure.step("Ожидаем, пока элемент {locator} станет видимым")
    def wait_for_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидаем, пока все элементы {locator} станут видимыми")
    def wait_for_all_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_all_elements_located(locator))

    @allure.step("Ожидаем, пока все элементы {locator} появятся в DOM")
    def wait_for_all_present(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_all_elements_located(locator))
    
    @allure.step("Ожидаем, пока элемент {locator} станет кликабельным")
    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))

    @allure.step("Скроллим элемент {element} в видимую область")
    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step("Переключаемся на новую вкладку")
    def switch_to_new_window(self):
        current_window = self.driver.current_window_handle
        all_windows = self.driver.window_handles
        for window in all_windows:
            if window != current_window:
                self.driver.switch_to.window(window)
                break

    @allure.step("Ожидаем появления элемента по локатору")
    def wait_for_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))