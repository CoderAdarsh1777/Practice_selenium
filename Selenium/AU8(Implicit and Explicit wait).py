from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()
driver.implicitly_wait(2)

driver.find_element(By.XPATH, "//input[@type='search']").send_keys("ber")
time.sleep(2)
expectednames=["Cucumber - 1 Kg","Raspberry - 1/4 Kg","Strawberry - 1/4 Kg"]
actuallist=[]
# names = driver.find_elements(By.XPATH, "//div[@class='products']/div/h4")
# for name in names:
#     assert name.text in expectednames
results = driver.find_elements(By.XPATH, "//div[@class='products']/div")
count = len(results)
assert count > 0
for result in results:
    actuallist.append(result.find_element(By.XPATH, "h4").text)
    result.find_element(By.XPATH, "div/button").click()

assert expectednames == actuallist

driver.find_element(By.XPATH, "//img[@alt='Cart']").click()
driver.find_element(By.CSS_SELECTOR, "button[type='button']").click()

# Sum Validation
totals = driver.find_elements(By.XPATH, "//tr/td[5]/p")
sum = 0
for total in totals:
    sum += int(total.text)
totalamount = int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text)
assert sum == totalamount
driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.XPATH, "//button[@class='promoBtn']").click()
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))
discountedpercentage = driver.find_element(By.CSS_SELECTOR, ".discountPerc").text
discountedamount = float(driver.find_element(By.CSS_SELECTOR, ".discountAmt").text)
assert discountedamount < sum
assert discountedpercentage == "10%"
print(driver.find_element(By.CSS_SELECTOR, ".promoInfo").text)
driver.find_element(By.XPATH, "//div[@class='products']/div/button").click()
driver.find_element(By.XPATH, "//div[@class='wrapperTwo']/div/select/option[@value='India']").click()
driver.find_element(By.CSS_SELECTOR,".chkAgree").click()
time.sleep(2)

