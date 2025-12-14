from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time
import openpyxl

def update_excel_data(filepath, Searchterm, colname, new_value):
    book = openpyxl.load_workbook(filepath)
    sheet = book.active
    Dict = {}

    for i in range(1, sheet.max_column+1):
        if sheet.cell(row=1, column=i).value == colname:
            Dict["col"] = i

    for i in range(1, sheet.max_row+1):
        for j in range(1, sheet.max_column+1):
            if sheet.cell(row=i, column=j).value == Searchterm:
                Dict["row"] = i
    
    sheet.cell(row=Dict["row"], column=Dict["col"]).value = new_value
    book.save(filepath)

fruitname = "Apple"
newValue = "999"

filepath = "C:\\Users\\adarsing\\Downloads\\download.xlsx"

chromeoptions = webdriver.ChromeOptions()
# chromeoptions.add_argument("headless")

driver = webdriver.Chrome(options=chromeoptions)
driver.get("https://rahulshettyacademy.com/upload-download-test/")
driver.implicitly_wait(5)


# Download the file
driver.find_element(By.ID, "downloadButton").click()

# Edit the excel with the updated value
update_excel_data(filepath, fruitname, "price", newValue)

# Uploading the file in the webapp
file_upload = driver.find_element(By.XPATH, "//input[@type='file']")
file_upload.send_keys(filepath)

wait = WebDriverWait(driver, 10)
toast_loacter = (By.CSS_SELECTOR, ".Toastify__toast-body div:nth-child(2)")
# xpath = "//div[@class='Toastify__toast-body']/div[2]"
wait.until(expected_conditions.visibility_of_element_located(toast_loacter))
print(driver.find_element(*toast_loacter).text)
pricecolumn = driver.find_element(By.XPATH, "//div[text()='Price']").get_attribute("data-column-id")
actualprice = driver.find_element(By.XPATH, "//div[text()='"+fruitname+"']/parent::div/parent::div/div[@id='cell-"+pricecolumn+"-undefined']").text
assert actualprice == newValue

time.sleep(2)