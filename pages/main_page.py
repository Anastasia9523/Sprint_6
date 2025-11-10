import allure
from .base_page import BasePage
from locators.main_page_locators import MainPageLocators as Locators
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By

class MainPage(BasePage):
    
    @allure.step("Закрываем баннер с cookie, если он есть на странице")
    def close_cookie_banner(self):
        try:
            banner = self.wait_for_visible(Locators.COOKIE_BANNER, timeout=5)
            if banner.is_displayed():
                close_btn = self.wait_for_clickable(Locators.COOKIE_CLOSE_BUTTON)
                close_btn.click()
        except:
            pass 

    @allure.step("Прокручиваем страницу до блока FAQ")
    def scroll_to_faq(self):
        faq_block = self.wait_for_visible(Locators.FAQ_BLOCK)
        self.scroll_into_view(faq_block)

    @allure.step("Кликаем по верхней кнопке 'Заказать'")
    def click_top_order(self):
        btn = self.wait_for_clickable(Locators.TOP_ORDER_BUTTON)
        self.scroll_into_view(btn)
        btn.click()

    @allure.step("Кликаем по нижней кнопке 'Заказать'")
    def click_bottom_order(self):
        btn = self.wait_for_clickable(Locators.BOTTOM_ORDER_BUTTON)
        self.scroll_into_view(btn)
        btn.click()

    @allure.step("Кликаем на вопрос в FAQ: {question_text}")
    def click_question(self, question_text):
        questions = self.get_elements(Locators.QUESTION_BLOCKS)
        for question in questions:
            if question_text in question.text:
                self.scroll_into_view(question)
                clickable_question = self.wait_for_clickable(Locators.QUESTION_BLOCKS)
                try:
                    clickable_question.click()
                except ElementClickInterceptedException:
                    self.driver.execute_script("arguments[0].click();", question)
                return
        raise Exception(f"Вопрос '{question_text}' не найден")

    @allure.step("Получаем текст ответа на вопрос: {question_text}")
    def get_answer_text(self, question_text):

        questions = self.get_elements(Locators.QUESTION_BLOCKS)
        for index, question in enumerate(questions):
            if question_text in question.text:
            
                answer_locator = (By.XPATH, f"({Locators.ANSWER_BLOCKS[1]})[{index + 1}]")
                answer_element = self.wait_for_visible(answer_locator)
                return answer_element.text.strip()

        raise Exception(f"Не найден ответ для вопроса: {question_text}")

    @allure.step("Кликаем по логотипу Самоката")
    def click_samokat_logo(self):
        self.click(Locators.SCOOTER_LOGO)

    @allure.step("Кликаем по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click(Locators.YANDEX_LOGO)
