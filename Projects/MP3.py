from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
driver.implicitly_wait(5)

wait = WebDriverWait(driver,10)

driver.switch_to.frame("courses-iframe")
navigationbar = driver.find_elements(By.CSS_SELECTOR, ".navigation li a")
# dropdown = driver.find_elements(By.CSS_SELECTOR, ".dropdown li")
for nav in navigationbar:
    if nav.text == "Courses":
        nav.click()

wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#heap_product-card-cta_1154395 span")))
# driver.find_element(By.CSS_SELECTOR, "#heap_product-card-cta_1154395").click()
driver.switch_to.default_content()
products = driver.find_elements(By.CSS_SELECTOR, "#product")
for prod in products:
    print(prod.text)
time.sleep(2)
