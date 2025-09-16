from pageobject.orderhistorypage import Order_history_Page


class DashboardPage:
    def __init__(self,page):
        self.page = page

    def select_orders_nav_link(self):
        self.page.locator('[routerlink="/dashboard/myorders"]').click()
        order_history_page= Order_history_Page(self.page)
        return order_history_page