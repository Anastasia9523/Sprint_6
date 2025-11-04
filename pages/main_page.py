import allure
from .base_page import BasePage
from locators.main_page_locators import MainPageLocators as Locators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
import time

class MainPage(BasePage):
    
    @allure.step("Закрываем баннер с cookie, если он есть на странице")
    def close_cookie_banner(self):
        try:
            banner = self.driver.find_element(*Locators.COOKIE_BANNER)
            if banner.is_displayed():
                close_btn = self.driver.find_element(*Locators.COOKIE_CLOSE_BUTTON)
                close_btn.click()

                WebDriverWait(self.driver, 5).until_not(EC.visibility_of_element_located(Locators.COOKIE_BANNER))
        except:
            pass 

    @allure.step("Прокручиваем страницу до блока FAQ")
    def scroll_to_faq(self):
        faq_block = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(Locators.FAQ_BLOCK))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", faq_block)

    @allure.step("Кликаем по верхней кнопке 'Заказать'")
    def click_top_order(self):
        btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(Locators.TOP_ORDER_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        btn.click()

    @allure.step("Кликаем по нижней кнопке 'Заказать'")
    def click_bottom_order(self):
        btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(Locators.BOTTOM_ORDER_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        btn.click()

    @allure.step("Кликаем на вопрос в FAQ: {question_text}")
    def click_question(self, question_text):
        questions = self.driver.find_elements(*Locators.QUESTION_BLOCKS)
        for question in questions:
            if question_text in question.text:
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", question)
                time.sleep(0.3)  
                try:
                    question.click()
                except ElementClickInterceptedException:
                    
                    self.driver.execute_script("arguments[0].click();", question)
                return
        raise Exception(f"Вопрос '{question_text}' не найден на странице")

    @allure.step("Получаем текст ответа на вопрос: {question_text}")
    def get_answer_text(self, question_text):
        questions = self.driver.find_elements(*Locators.QUESTION_BLOCKS)
        answers = self.driver.find_elements(*Locators.ANSWER_BLOCKS)
        for question, answer in zip(questions, answers):
            if question_text in question.text:
                return answer.text
        raise Exception(f"Ответ для вопроса '{question_text}' не найден")

    @allure.step("Кликаем по логотипу Самоката")
    def click_samokat_logo(self):
        self.click(Locators.SCOOTER_LOGO)

    @allure.step("Кликаем по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click(Locators.YANDEX_LOGO)

    @allure.step("Переключаемся на новую вкладку")
    def switch_to_new_window(self):
        current_window = self.driver.current_window_handle
        all_windows = self.driver.window_handles
        for window in all_windows:
            if window != current_window:
                self.driver.switch_to.window(window)
                break
