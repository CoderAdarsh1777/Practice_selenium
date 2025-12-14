from selenium import webdriver
from selenium.webdriver.common.by import By
import time

chromeoptions = webdriver.ChromeOptions()
chromeoptions.add_argument("headless")
chromeoptions.add_argument("--ignore-certificate-errors")

driver = webdriver.Chrome(options=chromeoptions)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
driver.implicitly_wait(5)

driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
driver.get_screenshot_as_file("screen.png")

# To store the screeshot at different locations
# Method - 1
# driver.get_screenshot_as_file(r"C:\Users\adarsing\Pictures\Screenshots\screen.png") 

# Method - 2
# driver.get_screenshot_as_file("C:/Users/adarsing/Pictures/Screenshots/screen.png")

# Method - 3
# driver.get_screenshot_as_file("C:\\Users\\adarsing\\Pictures\\Screenshots\\screen.png")
