import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.excel_reader import get_excel_data
from utils.logger import get_logger

logger=get_logger()

@pytest.mark.parametrize("data", get_excel_data("test_data/login_data.xlsx", "Sheet1"))
def test_login(setup, data):
    logger.info("Test started")
    login_page = LoginPage(setup)
    inventory_page = InventoryPage(setup)

    login_page.login(data["username"], data["password"])

    if data["expected"] == "success":
        assert inventory_page.get_page_title() == "Products"
    else:
        assert "Epic sadface" in login_page.get_error_message()