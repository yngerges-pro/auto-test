from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):

    CONTACT_LINK = (By.LINK_TEXT, "Contact")

    def open(self):
        self.driver.get("https://www.appearanywhere.com/")

    def go_to_contact_page(self):
        self.click(self.CONTACT_LINK)