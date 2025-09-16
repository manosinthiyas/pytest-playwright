from pageobject.order_details import Order_details


class Order_history_Page:
    def __init__(self, page):
        self.page = page

    def select_order(self,orderId):
        row = self.page.locator("tr").filter(has_text=orderId)
        row.get_by_role("button", name="View").click()
        order_details = Order_details(self.page)
        return order_details