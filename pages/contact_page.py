from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ContactPage(BasePage):

    NAME = (By.NAME, "your-name")
    EMAIL = (By.NAME, "email")
    PHONE = (By.NAME, "phone")
    SUBJECT = (By.ID, "inputContactCat")
    STATE = (By.ID, "ctl00_MainContent_StateDropDownList")
    MESSAGE = (By.ID, "inputMessage")
    SUBMIT = (By.XPATH, "//input[@type='submit']")

    def fill_name(self, name):
        self.type(self.NAME, name)

    def fill_email(self, email):
        self.type(self.EMAIL, email)

    def fill_phone(self, phone):
        self.type(self.PHONE, phone)

    def fill_subject(self, subject):
        self.select(self.SUBJECT, subject)
    
    def fill_state(self, state):
        self.select(self.STATE, state)

    def fill_message(self, message):
        self.type(self.MESSAGE, message)

    def submit(self):
        self.click(self.SUBMIT)

    def fill_contact_form(self, name, email, phone, subject, state, message):
        self.fill_name(name)
        self.fill_email(email)
        self.fill_phone(phone)
        self.fill_state(state)
        self.fill_subject(subject)
        self.fill_message(message)