from selenium.webdriver.common.by import By
from PageObjects.Shop import ShopPage
from utils.browserutils import BrowserUtils

class Loginpage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.checkbox = (By.XPATH, "//label[@class='text-info']/span/input")
        self.submitbutton = (By.CSS_SELECTOR, "#signInBtn")


    def login(self, username, password):
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submitbutton).click()
        shop_page = ShopPage(self.driver)
        return shop_page
