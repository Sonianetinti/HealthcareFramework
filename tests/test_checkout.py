from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.overview_page import OverviewPage
from pages.base_page import BasePage

def test_checkout_flow(setup):
    driver = setup

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)
    overview_page = OverviewPage(driver)

    login_page.login("standard_user", "secret_sauce")

    assert inventory_page.get_page_title() == "Products"

    inventory_page.add_to_cart()
    inventory_page.go_to_cart()

    cart_page.click_checkout()

    checkout_page.enter_details("John", "Doe", "500001")
    checkout_page.click_continue()

    overview_page.click_finish()

    assert overview_page.is_order_successful()