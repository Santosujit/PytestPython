import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from pageObjects.login import LoginPage
from utils.apiBaseFramework import APIUtils


scenarios('features/orderTransaction.feature')

#u r giving here the path features/orderTransaction.feature
#To access variables and data from one method to another method here we created this Fixure
#U can access a fixture as a parameter of a method
#Below fixture is returning an empty dictionary
#If a fixture is there in a method, the fixture'll be executed 1st, and whatever it is returing
#It'll be stored in that fixture variable which is passed as parameter

@pytest.fixture
def shared_data():
    return {}


@given(parsers.parse('place the item order with {username} and {password}'))
       #place the item order with {username} and {password} -->this copy from feature file, paste here
       #parsers.parse('place the item order with {username} and {password}')
       #when u write parsers.parse-->then it'll not consider whatever coming as string only
       #It will know that evaluation expression are there like {username}
       #{username} 'll come from feature file and fall here , then go to fall in below method variable
       #if u don't write parsers.parse then it'll conside everything oming afetr it as string
        #from feature files usename
        #'ll come and sit on {username}, then it will go to below, here curly braces needed
        #@given means its running the Given statement written in Feature file
def place_item_order(playwright, username, password, shared_data):
    user_credentials = {}   #Empty Dictionary
    user_credentials["userEmail"] = username #userEmail is the key
    user_credentials["userPassword"] = password
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)
    shared_data['order_id'] = orderId  #key value pair Dictionary, storing the order id
    #storing the order id in the fixture so tha u can use order id everywhere


@given('the user is on landing page')
     #the user is on landing page-->this copy feom feature file and paste here
     #here we don't need parsers.pasrse as its a string only, no value from it is expected
def user_on_landing_page(browserInstance, shared_data):
    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    shared_data['login_page'] = loginPage  #storing in the dictionary, key-value pair


@when(parsers.parse('I login to portal with {username} and {password}'))
def login_to_portal(username, password, shared_data):
    loginPage = shared_data['login_page']  #retrieving the Dictionary,
    # stored in previous method
    dashboardPage = loginPage.login(username, password)
    shared_data['dashboard_page'] = dashboardPage  #u need this dashboardPage later
    #so store in fixture dictionary so thta u can access everywhere


@when('navigate to orders page')
def navigate_to_orders_page(shared_data):
    dashboardPage = shared_data['dashboard_page']  #retrieving dashboardPage stored
                                                   #in the Dictionary
    orderHistoryPage = dashboardPage.selectOrdersNavLink() #use dashboardPage here

    shared_data['orderHistory_page'] = orderHistoryPage
                         #Storing orderHistoryPage in shared_data fixture Dictionary


@when('select the orderId')
def select_order_id(shared_data):
    orderHistoryPage = shared_data['orderHistory_page'] #retrieving orderHistoryPage
    orderId = shared_data['order_id'] #retrieving orderId from fixture dictionary
    ordersDetailsPage = orderHistoryPage.selectOrder(orderId)
    shared_data['orderDetails_page'] = ordersDetailsPage #create an entry for ordersDetailsPage
                                            #or store ordersDetailsPage in fixtue dictionary


@then('order message is successfully displayed')
def order_message_successfully_displayed(shared_data):
    ordersDetailsPage = shared_data['orderDetails_page']
                        #retrieving ordersDetailsPage from fixture dictionary
    ordersDetailsPage.verifyOrderMessage()
