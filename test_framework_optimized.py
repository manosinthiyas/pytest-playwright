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
@pytest.mark.smoke
@pytest.mark.parametrize('user_credential',user_credential_list)
def test_e2eweb_api(playwright: Playwright,browser_instance, user_credential):
    user_email = user_credential["username"]
    user_password = user_credential["password"]

    # Assuming you have APIUtils implemented properly
    apiutils = APIUtils()
    orderId = apiutils.create_order(playwright,user_credential,)

    # Login
    login = LoginPage(browser_instance)
    # rl
    dashboard_page =  login.login(user_email,user_password)

    #verify order
    order_history_page = dashboard_page.select_orders_nav_link()
    order_details = order_history_page.select_order(orderId)
    order_details.verify_order_msg()
    time.sleep(5)

