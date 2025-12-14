from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

driver = webdriver.Chrome()
driver.get("https://www.amazon.com")
driver.maximize_window()

driver.implicitly_wait(2)

# ------ Signin -----------
driver.find_element(By.CSS_SELECTOR, "#nav-link-accountList a").click()
driver.find_element(By.XPATH, "//input[@type='email']").click()
driver.find_element(By.XPATH, "//input[@type='email']").send_keys("7268088958")
driver.find_element(By.CSS_SELECTOR, "#claim-input-dropdown").click()
countrycodes = driver.find_elements(By.CSS_SELECTOR, ".a-popover-inner ul li a")
for countrycode in countrycodes:
    if countrycode.text == "India +91":
        countrycode.click()
driver.find_element(By.CSS_SELECTOR, ".a-button-input").click()
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located(By.CSS_SELECTOR, "//div[contains(text(),'Something’s not right. Try again.')]"))
""""

driver.find_element(By.XPATH, "//a[@class='nav-a nav-a-2 icp-link-style-2']").click()
languages = driver.find_elements(By.XPATH, "//span[@class='a-label a-radio-label']/span")
for language in languages:
    if language.text == "español - ES - Traducción":
        language.click()
driver.find_element(By.CSS_SELECTOR,"#icp-currency-dropdown-selected-item-prompt").click()
currencies = driver.find_elements(By.CSS_SELECTOR, ".a-dropdown-link")
for currency in currencies:
    if currency.text == "INR - rupia india":
        currency.click()
driver.back()
departments = driver.find_elements(By.CSS_SELECTOR, ".nav-search-dropdown option")
for department in departments:
    if department.text == "Arts & Crafts":
        department.click()
deleverycountry = driver.find_element(By.CSS_SELECTOR, "#nav-global-location-popover-link").click()
deleverycountry2 = driver.find_element(By.XPATH, "//span[@class='a-button-dropdown a-button a-button-span12']").click()
countriesdelevery = driver.find_elements(By.CSS_SELECTOR, ".a-popover-inner ul li a")
for countries in countriesdelevery:
    if countries.text == "Indonesia":
        countries.click()
driver.find_element(By.CSS_SELECTOR, ".a-button-inner button").click()
# driver.find_element(By.XPATH, "//span[@class='hm-icon-label']").click()
 
"""

time.sleep(2)
