import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from PageObjects.sortingtable import Sorting

def test_sort(browserinvoke):
    driver = browserinvoke

    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    driver.implicitly_wait(5)

    sorting = Sorting(driver)

    # Getting the title of the page using the parent class
    print(sorting.getTitle())

    # Click on header
    sorting.sorting_table()
    