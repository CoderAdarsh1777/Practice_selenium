import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import json
from PageObjects.Login import Loginpage

test_data_path = os.path.join(os.path.dirname(__file__), "..", "data", "test_endtoendframework.json")
with open(test_data_path, "r") as f:
    test_data = json.load(f)
    test_list = test_data["data"]

@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(browserinvoke, test_list_item):
    driver = browserinvoke
    driver.get(test_list_item["link"])

    # Login Page
    loginpage = Loginpage(driver)
    print(loginpage.getTitle())
    selectproduct = loginpage.login(test_list_item["username"], test_list_item["password"])

    # selectproduct = ShopPage(driver)
    print(selectproduct.getTitle())
    selectproduct.add_to_cart(test_list_item["phonename"])
    selectproduct.go_to_cart()

    # Handling auto suggestive dropdown
    selectproduct.dropdown(test_list_item["countryname"])

    # Clicking on the terms and conditions checkbox and then on purchase button
    refinedtext = selectproduct.agreepurchase()
    expected_linetobeprinted = "Success! Thank you! Your order will be delivered in next few weeks :-)."
    assert refinedtext == expected_linetobeprinted