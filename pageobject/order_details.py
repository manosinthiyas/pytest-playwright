from playwright.sync_api import expect


class Order_details:
    def __init__(self,page):
        self.page = page
    def verify_order_msg(self):
        expect(self.page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")