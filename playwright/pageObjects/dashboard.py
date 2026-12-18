from .ordersHistory import OrdersHistoryPage


class DashboardPage:

    def __init__(self, page):
        self.page = page

    def selectOrdersNavLink(self):
        self.page.get_by_role("button", name="ORDERS").click() #it'll take user to Orderhistory page
        orderHistoryPage = OrdersHistoryPage(self.page)
        return orderHistoryPage
