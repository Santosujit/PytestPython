from .orderDetails import OrderDetailsPage


class OrdersHistoryPage:
#1st thing u need is a constructor below as to catch the page object coming from test classes
    def __init__(self, page):
        self.page = page

    def selectOrder(self, orderId):
        row = self.page.locator("tr").filter(has_text=orderId)
        row.get_by_role("button", name="View").click()
        ordersDetailsPage = OrderDetailsPage(self.page)
        return ordersDetailsPage