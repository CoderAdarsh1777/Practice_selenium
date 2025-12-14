from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from utils.browserutils import BrowserUtils

class ShopPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.shop_link = (By.CSS_SELECTOR, "a[href*='shop']")
        self.products_list = (By.XPATH, "//div[@class = 'card h-100']/div/h4")
        self.script = "window.scrollBy(0,document.body.scrollHeight)"
        self.checkoutbutton = (By.CSS_SELECTOR, ".btn-primary")
        self.finalcheckout = (By.XPATH, "//button[contains(@class,'btn-success')]")
        self.elementlocation = (By.XPATH, "//div[@class='suggestions']/ul/li")
        self.dropdownsele = (By.XPATH, "//div[@class='suggestions']/ul/li/a")
        self.termsandconditioncheckbox = (By.XPATH, "//div[contains(@class,'checkbox-primary')]/label")
        self.purchasebutton = (By.XPATH, "//input[contains(@class,'btn-success')]")
        self.extractedtext = (By.XPATH, "//div[contains(@class,'alert-dismissible')]")

    def add_to_cart(self, productname):
        self.driver.find_element(*self.shop_link).click()
        products = self.driver.find_elements(*self.products_list)
        self.driver.execute_script(self.script)
        for product in products:
            if product.text == productname:
                product.find_element(By.XPATH, "parent::div/parent::div/div[2]/button").click()
    
    def go_to_cart(self):
        self.driver.find_element(*self.checkoutbutton).click()
        self.driver.find_element(*self.finalcheckout).click() 
    
    def dropdown(self, country_name):
        self.driver.find_element(By.CSS_SELECTOR, "#country").send_keys(country_name)
        wait = WebDriverWait(self.driver,10)
        wait.until(expected_conditions.visibility_of_all_elements_located(self.elementlocation))
        dropdownelements = self.driver.find_elements(*self.dropdownsele)
        for element in dropdownelements:
            if element.text == country_name:
                element.click()
                break

    def agreepurchase(self):    
        self.driver.find_element(*self.termsandconditioncheckbox).click()
        self.driver.find_element(*self.purchasebutton).click()
        webtext = self.driver.find_element(*self.extractedtext).text
        refinedtext = webtext.replace("×","").strip()
        return refinedtext

