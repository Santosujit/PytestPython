from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils

#Automation Scenario-->
#Log into Rahulshettyacademy/client website, Log in using UI, Create an Order using API,
#Catch the Order ID at the run time using API, then go to Order by UI, Verify the Order ID by UI
#Click on View on the Otrder Page, ande verify the order success message using UI
#So Its a UI+API Hybrid Framework.

def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()


    #Task is Log in, Add a Product to cart, Checkout, Order success message will come
    #Validate the Order ID by going to order history page
    #we are here mixing web and api automation
    #we are creating order through API automation, on aftyer checkout check the paylod
    #we are passing this payload directly bypassing Add to cart in API
    #But Logging and validating order ID from Order History through UI Automation

    #create order -> orderId
    api_utils = APIUtils()    #we r creating object of APIUtils class to call its methods
    orderId = api_utils.createOrder(playwright)  #we r calling createOrder() method which is returning the orderId

    #login
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("rahulshetty@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="Login").click()

    page.get_by_role("button", name="ORDERS").click()

    #orders History page-> order is present.
    row = page.locator("tr").filter(has_text=orderId)  #It'll search the entire page, all rows
    row.get_by_role("button", name="View").click() #it'll find the particular row containing the orderid
                                                        #and click the view icon present on that row
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    context.close()  #to free up memory

