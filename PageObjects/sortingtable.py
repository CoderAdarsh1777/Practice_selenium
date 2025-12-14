from selenium.webdriver.common.by import By
from utils.browserutils import BrowserUtils

class Sorting(BrowserUtils):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.clickheader = (By.XPATH, "//span[text()='Veg/fruit name']")
        self.table_data = (By.XPATH, "//tr/td[1]")

    def sorting_table(self):
        self.driver.find_element(*self.clickheader).click()

        # Collect all veggiename
        veggiesorted = []
        tabledata = self.driver.find_elements(*self.table_data)
        for data in tabledata:
            veggiesorted.append(data.text)

        originallybrowsersortedlist = veggiesorted.copy()

        # Sorting the rawdata table
        veggiesorted.sort()

        try:
            assert originallybrowsersortedlist == veggiesorted
            print("Testcase passed")
        except AssertionError as a:
            print("Testcase Failed: ",a)