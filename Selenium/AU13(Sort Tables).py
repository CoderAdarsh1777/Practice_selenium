from selenium import webdriver
from selenium.webdriver.common.by import By
import time

chromeoptions = webdriver.ChromeOptions()
chromeoptions.add_argument("headless")

driver = webdriver.Chrome(options=chromeoptions)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
driver.implicitly_wait(5)

# click on header
driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()

# Collect all veggiename
veggiesorted = []
tabledata = driver.find_elements(By.XPATH, "//tr/td[1]")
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
