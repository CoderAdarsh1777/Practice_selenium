from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
import time

# This part is only used when your company vpn does not allow the selenium to user chrome or you do not have the latest version of the chrome then you have to go on the google search chrome webdriver and download the webdriver manually to invoke the chrome and use it for the automation purpose.

# service_obj = Service("Path of the chrome webdriver manually downloaded")
# driver = webdriver.Chrome(service=service_obj)

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com")
driver.maximize_window()
print(driver.title)
print(driver.current_url)
time.sleep(2)