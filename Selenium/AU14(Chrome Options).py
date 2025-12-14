from selenium import webdriver
from selenium.webdriver.common.by import By
import time

chromeoptions = webdriver.ChromeOptions()
chromeoptions.add_argument("--start-maximized")
chromeoptions.add_argument("headless")

driver = webdriver.Chrome(options=chromeoptions)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
print(driver.title)