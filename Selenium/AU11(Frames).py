from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/iframe")
driver.maximize_window()
driver.implicitly_wait(5)

wait = WebDriverWait(driver,10)
alert = driver.find_element(By.CSS_SELECTOR,".tox-notification__body p").text
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".tox-notification__dismiss div svg"))).click()
textinframe = driver.find_element(By.TAG_NAME, "h3").text

"""
Switching Frame

driver.switch_to.frame("mce_0_ifr")
wait.until(expected_conditions.presence_of_element_located((By.ID, "tinymce")))
driver.find_element(By.ID, "tinymce").clear()
driver.find_element(By.ID, "tinymce").send_keys("I am able to automate frames.")
driver.switch_to.default_content()

"""
print(textinframe)
print(alert)
time.sleep(2)

