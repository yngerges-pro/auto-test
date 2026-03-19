from selenium import webdriver
from pages.home_page import HomePage
from pages.contact_page import ContactPage


def test_contact_form():

    driver = webdriver.Chrome()
    driver.maximize_window()

    home = HomePage(driver)
    contact = ContactPage(driver)

    home.open()
    driver.get("https://www.appearanywhere.com/contact-us")

    contact.fill_contact_form(
        "Automation Test",
        "test@test.com",
        "1234567890",
        "Results",
        "CA",
        "Testing the contact form using Page Object Model"
    )

    # comment out if you don't want to actually submit
    # contact.submit()

    driver.quit()