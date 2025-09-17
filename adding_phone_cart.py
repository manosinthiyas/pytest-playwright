import time
from itertools import product

from playwright.sync_api import Page, expect

def test_locators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("abcdefg")
    page.get_by_role("combobox").select_option("Teacher")
    # page.get_by_role("link",name="terms and conditions").click()
    page.get_by_text("I Agree to the ").click()
    # page.locator("#terms").check()
    page.get_by_role("button",name="Sign In").click()


    # #add item to the cart:
    # product_to_add=["iphone X","Blackberry","Nokia Edge"]
    # for item in product_to_add:
    #     product=page.locator("app-card").filter(has_text=item)
    #     product.get_by_role("button").click()
    #
    # page.locator(".btn-primary").click()
    # expect(page.locator(".media-body")).to_have_count(3)

    time.sleep(5)
