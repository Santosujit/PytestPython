import json
#pytest --browser_name chrome -m smoke -n 3 --tracing on --html=report.html

import pytest
from playwright.sync_api import Playwright, expect

from pageObjects.login import LoginPage  #from login class we r importing LoginPage
from pageObjects.dashboard import DashboardPage
from utils.apiBaseFramework import APIUtils
# Json file -> create a util to convert the JSON to Python's List or Dictionary->then access into test.
#Automation Scenario-->
#Log into Rahulshettyacademy/client website, Log in using UI, Create an Order using API,
#Catch the Order ID at the run time using API, then go to Order by UI, Verify the Order ID by UI
#Click on View on the Otrder Page, ande verify the order success message using UI
#So Its a UI+API Hybrid Framework.

with open('playwright/data/credentials.json', encoding='utf-8') as f:     #In this Line we r we r opening the JSON
                                             #storing in f reference variable, then passing f to load() method
                             #which converts JSON to Python object and store the python as object in test_data

    test_data = json.load(f)  #test_data is a dictionary now in python term, key-value pair
    print(test_data)
    user_credentials_list = test_data['user_credentials']  #this is a List having two index, 2 items
                                              #user_credentials is the key, value is List


@pytest.mark.smoke  #this will be a smike test, u run when u get a new build
                    #run from terminal pytest -m smoke
@pytest.mark.smoke #meaning that test case is smoke test
#To run this smoke test from terminal pytest -m smoke

#we can't only run from tagging like smoke or regression but we can run based on test case name too
#suppose u have to run all web and api integration then pytest -k web_api
#(it'll search all test cases where web_api keyword is written)

@pytest.mark.parametrize('user_credentials', user_credentials_list)
            #@pytest.mark.parametrize giving heads up that,  I am going to parameterize it
            #In this test user_credentials_list it'll pick zeroth index item from this list 1st, n run it
            #then remaining and run it
#when fetching items from list user_credentials_list, it 'll store in variable decalred on left on top user_credentials
#Every Python function needs a fixture, 1st it 'll execute the fixture then go down to other execution below
def test_e2e_web_api(playwright: Playwright, browserInstance, user_credentials):
                      #user_credentials is a fixture above, it shud return user_credentials List, we'll mk sure that
                      #This user_credentials fixture returns UserEmail and Password in each iteration
        #As shown above Playwright is the default fixture,user-credentials fixture will bring username, password list
        #browserInstance fxture, will return a page which will be used everywhere
        #browserInstance fixture launches the browser in chrome or firefox whatever passed from command prompt

    userName = user_credentials["userEmail"] #user_credentials is a dictionary, so user_credentials[key]
    password = user_credentials["userPassword"]

    #create order -> orderId
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials) #sending this as parameter user_credentials

    loginPage = LoginPage(browserInstance) #browserInstance sent as an argument, it'll be caught in login class constructor
                        #Upon this Object creation, LoginPage Constructor 'll be calld
    loginPage.navigate()
    dashboardPage = loginPage.login(userName, password)
                    #login(userName, password) is returning dashboardPage, so catch using vaiable dashboardPage
                    #extracted userName, password from Dictionary and sending as arguments here

    orderHistoryPage = dashboardPage.selectOrdersNavLink() #selectOrdersNavLink() is returning orderHistoryPage
                                                        #so catch here in variable orderHistoryPage
    ordersDetailsPage = orderHistoryPage.selectOrder(orderId) #selectOrder(orderId) method is returning
                                                             # ordersDetailsPage, so catch it in ordersDetailsPage
    ordersDetailsPage.verifyOrderMessage()

