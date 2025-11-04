from selenium.webdriver.common.by import By 

class MainPageLocators:

    TOP_ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g' and text()='Заказать']")
    BOTTOM_ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    
    SCOOTER_LOGO = (By.XPATH, "//img[@alt='Scooter']")
    YANDEX_LOGO = (By.CSS_SELECTOR, 'img[alt="Yandex"]')

    COOKIE_BANNER = (By.CLASS_NAME, "App_CookieConsent__1yUIN")
    COOKIE_CLOSE_BUTTON = (By.CLASS_NAME, "App_CookieButton__3cvqF")

    FAQ_BLOCK = (By.CLASS_NAME, "accordion")
    QUESTION_BLOCKS = (By.CLASS_NAME, "accordion__button")
    ANSWER_BLOCKS = (By.CLASS_NAME, "accordion__panel")