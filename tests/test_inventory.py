from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_add_and_remove_item(setup):
    login_page = LoginPage(setup)
    inventory_page = InventoryPage(setup)

    login_page.login("standard_user", "secret_sauce")

    inventory_page.add_to_cart()
    inventory_page.remove_item()

    assert "inventory" in setup.current_url