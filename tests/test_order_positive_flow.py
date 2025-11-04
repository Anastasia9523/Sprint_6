import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Data

@pytest.mark.parametrize("order_data, entry_point", [
    (Data.ORDER_DATA[0], "top"),
    (Data.ORDER_DATA[1], "bottom")
])
def test_order_positive_flow(driver, order_data, entry_point):
    main_page = MainPage(driver)
    main_page.open(Data.SAMOKAT)
    main_page.close_cookie_banner()

    if entry_point == "top":
        main_page.click_top_order()
    else:
        main_page.click_bottom_order()

    order_page = OrderPage(driver)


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

    assert order_page.is_order_successful()