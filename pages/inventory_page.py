from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    add_to_cart_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
    remove_btn = (By.ID, "remove-sauce-labs-backpack")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    title =(By.CLASS_NAME,"title")

    def add_to_cart(self):
        self.do_click(self.add_to_cart_btn)

    def remove_item(self):
        self.do_click(self.remove_btn)

    def go_to_cart(self):
        self.do_click(self.cart_icon)

    def get_page_title(self):
        return self.get_text(self.title)