from playwright.sync_api import Playwright,Page
import time

#verify when there is no order
def intercept_request(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=68b92765f669d6cb0ab22964")

def test_intercept(page:Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*",intercept_request)
    page.get_by_placeholder("email@example.com").fill("rahulshetty@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    no_auth_text=page.locator(".blink_me").text_content()
    print(no_auth_text)
    time.sleep(5)
    # no_order_msg=page.locator(".mt-4").text_content()
    # print("No order msg:",no_order_msg)

