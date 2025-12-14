from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time

def Selecttheproduct(targetproduct):
    # products = driver.find_elements(By.XPATH, "//div[@class = 'card h-100']")
    products = driver.find_elements(By.XPATH, "//div[@class = 'card h-100']/div/h4")
    driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
    for product in products:
        if product.text == targetproduct:
            product.find_element(By.XPATH, "parent::div/parent::div/div[2]/button").click()

def autosuggestive(country_name):
    driver.find_element(By.CSS_SELECTOR, "#country").send_keys(country_name)
    wait = WebDriverWait(driver,10)
    wait.until(expected_conditions.visibility_of_all_elements_located((By.XPATH, "//div[@class='suggestions']/ul/li")))
    dropdownelements = driver.find_elements(By.XPATH, "//div[@class='suggestions']/ul/li/a")
    for element in dropdownelements:
        if element.text == country_name:
            element.click()
            break

def printtheproductdetails():
    commonselector = driver.find_element(By.XPATH, "//div[@class='media-body']")
    nameofthephone = commonselector.find_element(By.XPATH, "h4/a").text
    nameofthecart = commonselector.find_element(By.XPATH, "h5").text
    statusofthephone = commonselector.find_element(By.XPATH, "span[2]/strong").text
    log = "Name of the phone selected by you: "+nameofthephone+", name of the cart: "+nameofthecart+", status of the phone: "+statusofthephone
    return log

chromeoptions = webdriver.ChromeOptions()
# chromeoptions.add_argument("headless")

driver = webdriver.Chrome(options=chromeoptions)
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.implicitly_wait(5)

# Click on the shop button
driver.find_element(By.CSS_SELECTOR, "a[href*='shop']").click()
# driver.find_element(By.XPATH, "//a[contains(@href,'shop')]")

# Select product based on their names
phonename = "Samsung Note 8"
Selecttheproduct(phonename)

# Click on checkout button
driver.find_element(By.CSS_SELECTOR, ".btn-primary").click()

# Printing the details of the phone customer selected
print(printtheproductdetails())

# Click on the final checkout button
driver.find_element(By.XPATH, "//button[contains(@class,'btn-success')]").click()  

# Handling auto suggestive dropdown
name = "India"
autosuggestive(name)

# Clicking on the checkbox
driver.find_element(By.XPATH, "//div[contains(@class,'checkbox-primary')]/label").click()

# Clicking on the purchase
driver.find_element(By.XPATH, "//input[contains(@class,'btn-success')]").click()
webtext = driver.find_element(By.XPATH, "//div[contains(@class,'alert-dismissible')]").text
refinedtext = webtext.replace("×","").strip()

# Testing assertion
expected_linetobeprinted = "Success! Thank you! Your order will be delivered in next few weeks :-)."
try:
    assert refinedtext == expected_linetobeprinted
    print("The testcase is passed.")
except Exception as e:
    print("The testcase is failed:",e)

time.sleep(2)