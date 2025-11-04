from pages.main_page import MainPage
from data import Data
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_samokat_logo(driver):
    main_page = MainPage(driver)
    main_page.open(Data.SAMOKAT)
    main_page.close_cookie_banner()

    main_page.click_samokat_logo()
    assert main_page.driver.current_url == Data.SAMOKAT

def test_yandex_logo(driver):
    main_page = MainPage(driver)
    main_page.open(Data.SAMOKAT)
    main_page.close_cookie_banner()

    main_page.click_yandex_logo()

    # Ждем появления новой вкладки
    WebDriverWait(main_page.driver, 10).until(lambda d: len(d.window_handles) > 1)
    main_page.switch_to_new_window()

    # Ждем, пока URL загрузится и будет содержать dzen.ru
    WebDriverWait(main_page.driver, 10).until(EC.url_contains("dzen.ru"))

    current_url = main_page.driver.current_url
    assert "dzen.ru" in current_url