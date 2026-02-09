from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SecureAreaPage(BasePage):
    SUCCESS_MESSAGE = (By.TAG_NAME, "h1")
    LOGOUT_BUTTON = (By.LINK_TEXT, "Log out")

    def get_message(self):
        return self.find(self.SUCCESS_MESSAGE).text

    def is_logout_button_visible(self):
        return self.find(self.LOGOUT_BUTTON).is_displayed()