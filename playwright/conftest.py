import pytest

#below parser is must needed to register the value sent globally from Terminal or command prompt
#After register only, other method will read the value for example which browser chrome or firefox
#we'll be passing --browser_name' from terminal so mentioned below
#action="store", what is the action, storing the value of the browser name
#default="chrome", if nothing is passed from terminal, then run in chrome
#This is just comment help="browser selection"

#and the second parser is taking URL name from terminal
# if nothing given from terminal it 'll take default="https://rahulshettyacademy.com/client"
#u can give QA, Prod, Staging, UAT everything here

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )
    parser.addoption(
        "--url_name", action="store", default="https://rahulshettyacademy.com/client", help="server selection"
    )


@pytest.fixture(scope="session")
def user_credentials(request): #Using request in Pytest we can access any global or local variable
    return request.param  #1st it'll go to function where this user_credentials is there
                          #then request.param, will bring any parameter associated with that function
                          #And the parameter is user_credentials

#fixture can be used accross the project, every test can consume that

@pytest.fixture
def browserInstance(playwright, request): #request is Global Python fixture, with the helkp of request
                                       #u can access global variable, and local variable request.param
                    #here u mark we have not given scope='session', as we are running test cases parallelly
                    #scope=session means, use the same browser again and again for all test cases
                    #token 'll be shared and it 'll miss the log in screen directly jumping to Dashboard
                    #so avoid putting scope=session when runnings TCs parallelly
    browser_name = request.config.getoption("browser_name") #this is the way to access global variable
    url_name = request.config.getoption("url_name")
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":                           #mark the elseif syntax in python its elif
        browser = playwright.firefox.launch(headless=False)
#above lines says if browser name is chrome launch chrome, if firefox then launch firefox
    context = browser.new_context()
    page = context.new_page()
    #page.goto(url_name)
    yield page
    context.close()
    browser.close()
#we can close the DB connection if any as shown above for context and browser
#2 times, 1st run opened browser and completed, homepage
#The concept of yield, its kind of return but with a catch or caveat
#before yield lines'll be executed, then othe methods, then after yield lines'll be executed
#yield is kind of tearDown() method
#we can write setUp() and tearDown() method inside same function declaration as shown above