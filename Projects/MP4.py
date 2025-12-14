from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time


chromeoption = webdriver.ChromeOptions()
# chromeoption.add_argument("headless")
driver = webdriver.Chrome(options=chromeoption)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.implicitly_wait(5)


driver.find_element(By.ID, "openwindow").click()
windowopened = driver.window_handles
driver.switch_to.window(windowopened[1])
print(driver.find_element(By.XPATH, "//div[@class='section-title mt-50']/h2").text)

time.sleep(2)
