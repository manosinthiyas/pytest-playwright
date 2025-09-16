import time
from itertools import product

from playwright.sync_api import Page, expect

# def test_locators(page:Page):
#     page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
#     for index in range(page.locator("th").count()):
#         if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
#             price_colval=index
#             print(f"Price column value is: {price_colval}")
#             break;
#     ricerow=page.locator("tr").filter(has_text="Rice")
from playwright.sync_api import Page

def test_locators(page: Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    # Find the index of the "Price" column
    headers = page.locator("th")
    count = headers.count()

    for i in range(count):
        if headers.nth(i).inner_text() == "Price":
            price_col_index = i
            break
    else:
        raise Exception("Price column not found")

    #Find the row containing "Rice"
    rice_rows = page.locator("table tbody tr").filter(has_text="Rice")

    for i in range(rice_rows.count()):
        row = rice_rows.nth(i)
        if row.is_visible():
            rice_row = row
            break
    # rice_row = page.locator("tr").filter(has_text="Rice").nth(0) #here we are getting two elements in the name rice
    print("Rice row text:", rice_row.inner_text().split()[0])
    expect(rice_row.locator("td").nth(price_col_index)).to_have_text("37")




