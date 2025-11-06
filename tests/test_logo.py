import allure
from pages.main_page import MainPage
from data import Data


@allure.epic("Главная страница")
@allure.feature("Логотипы")
class TestLogos:

    @allure.title("Проверяем, что клик по логотипу Самоката не уводит со страницы")
    def test_samokat_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open(Data.SAMOKAT)
        main_page.close_cookie_banner()

        main_page.click_samokat_logo()
        current_url = main_page.get_current_url()

        assert current_url == Data.SAMOKAT, "После клика по логотипу Самоката открывается неверная страница"

    @allure.title("Проверяем, что клик по логотипу Яндекса открывает новую вкладку с Dzen")
    def test_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open(Data.SAMOKAT)
        main_page.close_cookie_banner()

        main_page.click_yandex_logo()
        main_page.wait_for_new_tab_to_open()
        main_page.switch_to_new_window()
        main_page.wait_for_url_contains("dzen.ru")

        current_url = main_page.get_current_url()
        assert "dzen.ru" in current_url, "После клика по логотипу Яндекса не открывается Dzen"
