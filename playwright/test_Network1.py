import pytest
from playwright.sync_api import Page, Playwright, expect
from utils.apiBase import APIUtils

fakePayloadOrderResponse = {"data": [], "message": "No Orders"} #this response comes when there is no order
                                         #Delete all order and click on order page this response 'll come
#Here we are mocking or changing the response which came from server, and before going to browser
#we change the response and fullfill the response in our own way and send it to browser
#Browser read it and render it then
#Here te test case is when there is no order,
# whether u r getting the No order message or not on clicking order link on top when there are no orders
#-> api call from browser-> api call contact server return back response to browser-> browser use response to generate html
#Even if there are lots orders, and you want to test this whether No message is coming or not
#then for testing, you don't have to delete all orders, and lcick on oredrs
#Just you have to intercept the response coming from server,Push the mockPaylodresponse to browser
#Browser will read this fake response, and show the No order message at run time
#So At run time there is no order but truely there are orders
#this mocking of resposne and intercepting resposnee u used for testing only

def intercept_response(route):
    route.fulfill(
        json=fakePayloadOrderResponse
    )


@pytest.mark.smoke
def test_Network_1(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
        #route method Playwright will keep on listening to the above request URL to happen, and handler handles it
    page.get_by_placeholder("email@example.com").fill("rahulshetty@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    #whenever the above click happens
    #https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/* will execute,
    # then execute th event intercept_response
    #intercept_response 'll do intercept the response coming from server, modify it with fakepayload
    # and fullfill the responses with this fakePayLoadResposne, then sends to the browser the fakepayload
    #Browser will read the fakepayload and show the HTML as No Order at run time


    order_text = page.locator(".mt-4").text_content()
    print(order_text)
