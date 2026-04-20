from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class OverviewPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    finish_btn = (By.ID, "finish")
    success_msg = (By.CLASS_NAME, "complete-header")

    def click_finish(self):
        self.do_click(self.finish_btn)

    def get_success_message(self):
        return self.get_text(self.success_msg)
    
    def is_order_successful(self):
        return "Thank you for your order!" in self.get_success_message()