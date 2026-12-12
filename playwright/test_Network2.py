import time

from playwright.sync_api import Page, Playwright, expect

from utils.apiBase import APIUtils


#Here we are mocking or changing the Request to the Server
#So we can mock or change the Request nd Response both

def interceptRequest(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6711e249ae2afd4c0b9f6fb0")


#After adding couple of products into cart, user is going to order page
#And clicking on view, 1st row view, It ill give order ID with other details for that product
#when user is clicking on view
#API request is https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6b1bcc2ff1e24e33a3f3d96d
#we are changing or mocking this request
#Just log in through other Account, and bring back their order id following above process
#And Pass this new order ID in the URL API Request
#It should not allow, User should not see other people's or Accout's order details
#It should say "You are not authorize to view this order", this message is coming or not
#Thats the test case

def test_Network_2(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*",interceptRequest)
        #route() method is listening to the above IRL being fired
        #as we have included *, it will listen to all products order
        #once it listened to, and founbd out then we want to interceptRequest the request
        #Thats why we created a interceptRequest() methos on top
        #on that method pass the new URL with new order ID by going to other account to trest
        #flow starts here, whenever u r listen to this URL even happening
        #once happenes, continue with the new URL given in interceptRequest() method

    page.get_by_placeholder("email@example.com").fill("rahulshetty@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    message = page.locator(".blink_me").text_content()
    print(message)

#when an user logs in, a token is generated, and sits on Local Storage
#Inspect->Application->Click on API->Local Storage->Bottom Token 'll be there
#This Token drives everything, u view product, add product, checkout
#All are handled by diff APIs, All APIs use this Token, the code is written like that

#The below test case log in, click on order, and see Your Oreders is visible or not
#But we will not log in using user id and password
#we will bypass log in
#we will get the token
#And using Javascript injection, we will pass the token
#to Local storage in key value pair as expected

def test_session_storage(playwright: Playwright):
    api_utils = APIUtils()  #creating an object of class "APIUtils" to access getToken() method
    getToken = api_utils.getToken(playwright,)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()  #its like opening a new window
    page = context.new_page()  #its like opening a tab
    #script to inject token in session local storage below
    #any javascript injection has to happen thorugh tiple quotes
    #setItem() method, sets the token in Local storage
    #from which Login API will take the Token and log in without us writing explicitlt log in steps
    #below f tells that whatever between curly braces are meant to be taken as variable
    #go and get the value of the variable whereever they are

    page.add_init_script(f"""localStorage.setItem('token','{getToken}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text('Your Orders')).to_be_visible()












