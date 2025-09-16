import time
from itertools import product

from playwright.sync_api import Page, expect

def test_locators(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button",name="hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #alert boxes
    page.on("dialog",lambda dialog:dialog.accept())
    page.get_by_role("button",name="Confirm").click()
    time.sleep(5)

    #iframe handling
    pageframe=page.frame_locator("#courses-iframe")
    pageframe.get_by_role("link",name="All Access plan").click()
    expect(pageframe.locator(".content-side h2")).to_contain_text("Happy Subscibers!")

    #hovering
    page.locator("#mousehover").hover()
    page.get_by_role("link",name="Top").click()


