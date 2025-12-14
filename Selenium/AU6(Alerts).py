from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

name = "Adarsh"
driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)
driver.find_element(By.CSS_SELECTOR, "#alertbtn").click()
alert = driver.switch_to.alert
alertText1 = alert.text
print(alertText1)
assert name is alertText1
alert.accept()

driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)
driver.find_element(By.CSS_SELECTOR, "#confirmbtn").click()
alert = driver.switch_to.alert
alertText2 = alert.text
print(alertText2)
alert.dismiss()


time.sleep(2)