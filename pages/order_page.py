import allure
from .base_page import BasePage
from locators.order_page_locators import OrderLocators as Locators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class OrderPage(BasePage):
    
    @allure.step("Заполняем личные данные: {name} {surname}, адрес: {address}, метро: {metro}, телефон: {phone}")
    def fill_personal_info(self, name, surname, address, metro, phone):
        self.fill(Locators.NAME_INPUT, name)
        self.fill(Locators.SURNAME_INPUT, surname)
        self.fill(Locators.ADDRESS_INPUT, address)
        self.fill(Locators.METRO_INPUT, metro)

        metro_options = WebDriverWait(self.driver, 10).until(EC.visibility_of_all_elements_located(Locators.METRO_OPTIONS))
        for option in metro_options:
            if metro.lower() in option.text.lower():
                option.click()
                break

        self.fill(Locators.PHONE_INPUT, phone)
        self.click(Locators.NEXT_BUTTON)

    @allure.step("Заполняем информацию по аренде: дата {date}, срок {rental_period}, цвет {color}, комментарий {comment}")
    def fill_rent_info(self, date, rental_period, color, comment):
        date_input = self.driver.find_element(*Locators.DATE_INPUT)
        date_input.clear()
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

        WebDriverWait(self.driver, 5).until_not(EC.visibility_of_element_located(Locators.CALENDAR_POPUP))

        self.click(Locators.RENTAL_DROPDOWN)
        rental_options = WebDriverWait(self.driver, 10).until(EC.visibility_of_all_elements_located(Locators.RENTAL_OPTIONS))
        selected_rental = False
        for option in rental_options:
            if rental_period.strip().lower() in option.text.strip().lower():
                option.click()
                selected_rental = True
                break
        if not selected_rental:
            raise Exception(f"Не удалось выбрать срок аренды: '{rental_period}'")


        color_map = {
            "чёрный жемчуг": "black",
            "серая безысходность": "grey"
        }

        if color not in color_map:
            raise Exception(f"Неизвестный цвет: '{color}'")

        input_id = color_map[color]


        labels = WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located(Locators.COLOR_CHECKBOXES))

        selected_color = False
        for label in labels:
            input_elem = label.find_element(By.TAG_NAME, "input")
            if input_elem.get_attribute("id") == input_id:
                self.driver.execute_script("arguments[0].click();", label)
                selected_color = True
                break
        if not selected_color:
            raise Exception(f"Не удалось выбрать цвет: '{color}'")


        self.fill(Locators.COMMENT_INPUT, comment)

    @allure.step("Подтверждаем заказ")
    def confirm_order(self):
        order_btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(Locators.ORDER_SUBMIT_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", order_btn)
        order_btn.click()

        confirm_btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(Locators.CONFIRM_BUTTON))
        confirm_btn.click()

    @allure.step("Проверяем, что заказ успешно оформлен")
    def is_order_successful(self):
        return self.is_element_visible(Locators.ORDER_SUCCESS_TITLE)
