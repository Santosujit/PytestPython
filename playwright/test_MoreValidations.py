import time
from traceback import print_tb

from playwright.sync_api import Page, expect


def test_UIChecks(page: Page):   #Its a function
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
        #above we are asserting or validating whether placeholder text is right or not
    page.get_by_role("button", name="Hide").click()
        #clicking on Hide button above
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()
       #As we v clicked on Hide, It should be hiddedn or invisible now, thats the check

    #AlertBoxes
    #when I am clicking on Confirm, Alert Dialog box opens
    #Its a non web component, you cant inspect there
    #so we will be writing a listener to listen to all dialog events
    #anywhere dialog appears it will accept.

    page.on("dialog", lambda dialog: dialog.accept())
        #event is dialog, this on function asking for a function as 2nd argumen
        #so we have to pass a function, it will be big so what we did we used lambda
        #Lamda is used to declare anonymous function, function without name
        #dialog event appears, it passes the dialog object, and upon it we accept
    time.sleep(3)
    page.get_by_role("button", name="Confirm").click()
    time.sleep(3)

    #MouseHover
    #1st mouse over the name mouse over, without selcting any value
    #2nd select the Top link option and click
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Top").click()



    #FramesHandling

    #frame is an HTML component inside another HTML Componet
    #page.locatoe 'll search inside entire page
    #But page.frame().locator() will search inside particular frame
    pageFrame = page.frame_locator("#courses-iframe")
         #1st we went inside the fame as above, then click on the link as below
    pageFrame.get_by_role("link", name="All Access plan").click()
         #then we want to check whether the Text Happy subscribers is present or not
    expect(pageFrame.locator("body")).to_contain_text(" Happy Subscibers!")
    # If we now we write here page again, the control 'll move back to main page'

    #Dyanamic WEb Table Handling
    #check the price of rice equals to 37, Table is dynamic, even Price column is dynamic
    #Tomorrow rice may come 1st,2nd,3rd row or column
    #identify the price column
    #identify rice row
    #extract the price of the rice-->this is the assignment

    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    #we will collect all the column names, and iterate the list
    #and found where rice column is there

    for index in range(page.locator("th").count()):
        #index will traverse starting from zero
        if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
            pricecolValue = index
            print(f"Price column value is {pricecolValue}") #we added a f in the beginning, so
                                #whatever inside curly braces it'll treat it as variable
            break
    riceRow = page.locator("tr").filter(has_text="Rice")
    expect(riceRow.locator("td").nth(pricecolValue)).to_have_text("37")
    #riceRow.locator() only searches inside that particular row

