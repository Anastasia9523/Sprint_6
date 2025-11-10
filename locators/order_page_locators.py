from selenium.webdriver.common.by import By 

class OrderLocators:

    ORDER_TOP_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g' and text()='Заказать']")
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_OPTIONS = (By.CLASS_NAME, "select-search__option")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    
    NEXT_BUTTON = (By.XPATH, "//button[contains(text(), 'Далее')]")

    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    CALENDAR_POPUP = (By.CLASS_NAME, "react-datepicker")
    RENTAL_DROPDOWN = (By.CLASS_NAME, "Dropdown-root")
    RENTAL_OPTIONS = (By.CSS_SELECTOR, ".Dropdown-option")  
    COLOR_CHECKBOXES = (By.CSS_SELECTOR, "div.Order_Checkboxes__3lWSI label.Checkbox_Label__3wxSf")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    
    ORDER_SUBMIT_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")

    CONFIRM_BUTTON = (By.XPATH, "//button[contains(text(),'Да')]")
    SUCCESS_MODAL = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ")
    CONFIRM_MODAL = (By.CLASS_NAME, "Order_Modal__YZ-d3") 
    ORDER_SUCCESS_TITLE = (By.XPATH, "//div[contains(text(), 'Заказ оформлен')]")
