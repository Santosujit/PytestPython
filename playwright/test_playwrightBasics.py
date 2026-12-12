import time

from playwright.sync_api import Page, expect, Playwright


# playwright.sync_api is a apackage, in which Page is a class, and page is object of Page class
#SyncAPI has Page class, which gives page fixture
#we can automate everything using sync_api
#async_api is for API Testing

def test_playwrightBasics(playwright):
    browser = playwright.chromium.launch(headless=False) #we are calling the chromium engine here
                                         #Chrome and Microsoft Edge uses chromium engine
                             #playwright test cases bydefault runs in headless fast mode
                          #we are here telling explicitly to run in headed mode
                          #its returning a broswer object
                          #chromium here means it will run for chrome and Microsof Edge which are based on chromium engine
    context = browser.new_context()  #in this browser context cookies everything are stored
    page = context.new_page()
    page.goto("https://www.rahulshettyacademy.com")

def test_playwrightShortcut(page:Page):
    page.goto("https://www.google.com")

def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
             #identify using label, the textbox associated with this label
             #make sure label tag is there
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
             #get_by_role method identify dropdown or combobox/checkbox/alert many things
             #take ther value of option by inspecting not from UI
             #If more than one dropdown or combobox is there, then diff way of handling it
             #creating a List and capturing through index
    #page.get_by_role("link", name="terms and conditions").click()
            #1st it'll search all the links onthe page,
            # then identify this named link, then click
    page.get_by_role("button", name="Sign In").click()
            #take the value not value of name attribute
    page.locator("#terms").check() #checking the checkbox, click() 'll work too
    time.sleep(5)


def test_WrongPsswordTest(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning") #deliberately providing wrong password
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
           #After clicking sign in , it will take some time to display the
           #Error message that wrong password
           #we need to capture that password and assert it
           #In Playwright Auto-wait concept is there
           #Even action like click or assertion will wait for page to be loaded visible
   # page.get_by_text("Incorrect username/password.") #It'll bring the component ssociated with this text
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()


def test_firefoxBrowser(playwright: Playwright):
   firefoxBrowser = playwright.firefox.launch(headless=False)
   context = firefoxBrowser.new_context()
   page = context.new_page()
   page.goto("https://rahulshettyacademy.com/loginpagePractise/")
   page.get_by_label("Username:").fill("rahulshettyacademy")
   page.get_by_label("Password:").fill("Learning")  # deliberately providing wrong password
   page.get_by_role("combobox").select_option("teach")
   page.locator("#terms").check()
   page.get_by_role("button", name="Sign In").click()
   expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
