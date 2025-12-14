from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

# ID, Xpath, CSS Selector, Class name, name, linktext

driver.find_element(By.NAME, "email").send_keys("Hello@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("Adarsh@1777")
driver.find_element(By.ID, "exampleCheck1").click()

# Xpath syntax = //tagname[@attribute='value']
# //div[@class='alert alert-success alert-dismissible']

driver.find_element(By.XPATH, "//input[@type='submit']").click()

# CSSselector syntax: tagname[attribute='value']  
# #id --> This is also an CSSselector
# .classname --> This is also an CSSselector

driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Adarsh Pratap Singh")
driver.find_element(By.CSS_SELECTOR, "#inlineRadio1")

# Grabbing the text of element (By.CLASS_NAME, "alert-success") into veriable message

message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)

assert "Success" in message

driver.find_element(By.XPATH, "(//input[@type='text'])[3]").send_keys("Hello again")

# Static Dropdowns

dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_index(0)
dropdown.select_by_visible_text("Female")

message2 = driver.find_element(By.XPATH, "//select/option[1]").text
message3 = driver.find_element(By.XPATH, "//select/option[2]").text
print(message2)
print(message3)
assert "Male" in message2
assert "Female" in message3

time.sleep(2)
