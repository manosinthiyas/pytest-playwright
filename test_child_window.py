import time
from itertools import product

from playwright.sync_api import Page, expect

def test_locators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.get_by_role("combobox").select_option("Teacher")
    page.get_by_role("link",name="terms and conditions").click()
    page.locator("#terms").check()
    page.get_by_role("button",name="Sign In").click()

    with page.expect_popup() as newPage_info:
        page.locator(".blinkingText").nth(0).click()
        childpage=newPage_info.value
        childwindowtext=childpage.locator(".red").text_content()
        print("child window extracted text:",childwindowtext)
        mailtext=childwindowtext.split()
        for word in mailtext:
            if '@' in word:
                email=word
                break
        print("Mail id from child window:",email)
        assert email == "mentor@rahulshettyacademy.com"
        print(email == "mentor@rahulshettyacademy.com")  #this line will return true
        time.sleep(5)


