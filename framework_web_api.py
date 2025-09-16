from playwright.sync_api import Playwright, expect,sync_playwright
from API_Utils import APIUtils
import pytest
import json
import time

from pageobject.dashboard import DashboardPage
from pageobject.login_page import LoginPage
from pageobject.order_details import Order_details

with open(r"C:\Users\msivanandham\PycharmProjects\PythonProject\.venv\data\credential.json") as file:
    testdata = json.load(file)  # Converts JSON into a Python dictionary
    print(testdata)
    user_credential_list=testdata["credential"]

@pytest.fixture(scope="session")
def user_credential(request):
    return request.param
@pytest.mark.smoke
@pytest.mark.parametrize('user_credential',user_credential_list)
def test_e2eweb_api(playwright: Playwright,user_credential):
    user_email = user_credential["username"]
    user_password = user_credential["password"]
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Assuming you have APIUtils implemented properly
    apiutils = APIUtils()
    orderId = apiutils.create_order(playwright,user_credential)

    # Login
    login = LoginPage(page)
    login.navigate()
    dashboard_page =  login.login(user_email,user_password)

    # Navigate to My Orders
    # dashboard_page=DashboardPage(page)
    # dashboard_page.select_orders_nav_link()
    order_history_page = dashboard_page.select_orders_nav_link()
    order_details = order_history_page.select_order(orderId)
    order_details.verify_order_msg()
    # Wait for table to load (you might need to add a proper wait here)
    # page.wait_for_selector("tbody tr")
    #
    # rowcount = page.locator("tbody tr")
    # row_total = rowcount.count()
    #
    # print(f"Total rows found: {row_total}")
    #
    # for i in range(rowcount.count()):
    #     row = rowcount.nth(i)
    #     roworderid = row.locator("th").inner_text()  # ✅ Use inner_text() instead of text_content()
    #
    #     print(f"[Checking] Row {i}: roworderid = '{roworderid}', orderId = '{orderId}'")
    #
    #     if roworderid in orderId:
    #         print(f"[Match Found] Clicking row with order ID: {roworderid}")
    #         row.locator(".btn-primary").click()
    #         break

    #another approach to click view
    # row=page.locator("tr").filter(has_text=orderId)
    # row.get_by_role("button", name="View").click()

    context.close()
    time.sleep(5)

