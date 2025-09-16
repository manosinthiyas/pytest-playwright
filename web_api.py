from playwright.sync_api import Playwright, expect,sync_playwright
from API_Utils import APIUtils
import time

from framework_web_api import user_credential


def test_e2eweb_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Assuming you have APIUtils implemented properly
    apiutils = APIUtils()
    orderId = apiutils.create_order(playwright)

    # Login
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("rahulshetty@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="Login").click()

    # Navigate to My Orders
    page.locator('[routerlink="/dashboard/myorders"]').click()

    # Wait for table to load (you might need to add a proper wait here)
    page.wait_for_selector("tbody tr")

    rowcount = page.locator("tbody tr")
    row_total = rowcount.count()

    print(f"Total rows found: {row_total}")

    for i in range(rowcount.count()):
        row = rowcount.nth(i)
        roworderid = row.locator("th").inner_text()  # ✅ Use inner_text() instead of text_content()

        print(f"[Checking] Row {i}: roworderid = '{roworderid}', orderId = '{orderId}'")

        if roworderid in orderId:
            print(f"[Match Found] Clicking row with order ID: {roworderid}")
            row.locator(".btn-primary").click()
            break

    #another approach to click view
    # row=page.locator("tr").filter(has_text=orderId)
    # row.get_by_role("button", name="View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    context.close()
    # time.sleep(5)

