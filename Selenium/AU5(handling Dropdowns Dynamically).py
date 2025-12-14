from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

checkboxs = driver.find_elements(By.XPATH,"//input[@type='checkbox']")
# radiobuttons = driver.find_elements(By.XPATH, "//input[@name='radioButton']")
radiobuttons = driver.find_elements(By.CSS_SELECTOR, ".radioButton")

for checkbox in checkboxs:
    if checkbox.get_attribute("value") == "option2":
        checkbox.click()
        assert checkbox.is_selected()
        break

for radiobutton in radiobuttons:
    if radiobutton.get_attribute("value") == "radio2":
        radiobutton.click()
        assert radiobutton.is_selected()
        break

# driver.execute_script("window.scrollTo(0, 500)")
driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

assert driver.find_element(By.ID, "displayed-text").is_displayed()
driver.find_element(By.ID, "hide-textbox").click()
assert not driver.find_element(By.ID, "displayed-text").is_displayed()

time.sleep(2)