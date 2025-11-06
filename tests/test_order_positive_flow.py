import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Data
import allure

@allure.epic("Оформление заказа")
@allure.feature("Позитивные сценарии")
class TestOrderPositive:

    @allure.title("Позитивный сценарий заказа через верхнюю кнопку")
    def test_order_positive_flow_top_button(self, driver):
        main_page = MainPage(driver)
        main_page.open(Data.SAMOKAT)
        main_page.close_cookie_banner()
        main_page.click_top_order()

        order_page = OrderPage(driver)
        order_data = Data.ORDER_DATA[0]

        order_page.fill_personal_info(
            name=order_data["name"],
            surname=order_data["surname"],
            address=order_data["address"],
            metro=order_data["metro"],
            phone=order_data["phone"]
        )
        order_page.fill_rent_info(
            date=order_data["date"],
            rental_period=order_data["rental_period"],
            color=order_data["color"],
            comment=order_data["comment"]
        )
        order_page.confirm_order()

        assert order_page.is_order_successful(), "❌ Сообщение 'Заказ оформлен' не появилось!"


    @allure.title("Позитивный сценарий заказа через нижнюю кнопку")
    def test_order_positive_flow_bottom_button(self, driver):
        main_page = MainPage(driver)
        main_page.open(Data.SAMOKAT)
        main_page.close_cookie_banner()
        main_page.click_bottom_order()

        order_page = OrderPage(driver)
        order_data = Data.ORDER_DATA[1]

        order_page.fill_personal_info(
            name=order_data["name"],
            surname=order_data["surname"],
            address=order_data["address"],
            metro=order_data["metro"],
            phone=order_data["phone"]
        )

        order_page.fill_rent_info(
            date=order_data["date"],
            rental_period=order_data["rental_period"],
            color=order_data["color"],
            comment=order_data["comment"]
        )
        order_page.confirm_order()

        assert order_page.is_order_successful(), "❌ Сообщение 'Заказ оформлен' не появилось!"
