from selenium.webdriver.common.by import By
from pages.base_page import BasePage   # 🔥 MUST

class LoginPage(BasePage):   # 🔥 MUST inherit

    def __init__(self, driver):
        super().__init__(driver)   # 🔥 MUST call parent

    username_input = (By.ID, "user-name")
    password_input = (By.ID, "password")
    login_btn = (By.ID, "login-button")
    error_msg = (By.CSS_SELECTOR, "h3[data-test='error']")

    def login(self, username, password):
        self.do_send_keys(self.username_input, username)
        self.do_send_keys(self.password_input, password)
        self.do_click(self.login_btn)

    def get_error_message(self):
        return self.get_text(self.error_msg)   