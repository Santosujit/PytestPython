from .dashboard import DashboardPage

#.dashboard dot we added as login in pageObjects folder
#.dashboard means we r saying Python to search in the same pageObjects directroy where login is present

#This is Page Object Model Design pattern, here in this LoginPage class, I will write all actions
#I am performing on Log in Page, so see tomorrow if some failure happens in Log in page
#I don't have to search lots of files, rather I will come to this Log in Page file immediately to fic it
#Test class will call this action methods from here

class LoginPage:

    def __init__(self, page): #This is a Constructor is catching argument coming from test class
                            #page is local variable, to make it a class variable so that all methods
                            #can recognise it, we make it self.page, Now self.page is a class variable
                            #can be used inside any methods of this class
                            #page we got from testclass, we are assigning this to self.page local variable
        self.page = page

    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self,userEmail,userPassword): #userEmail,userPassword is coming from test class
        self.page.get_by_placeholder("email@example.com").fill(userEmail)
        self.page.get_by_placeholder("enter your passsword").fill(userPassword)
        self.page.get_by_role("button", name="Login").click()
                  #we know that after clicking click above, user 'll land in Dashboard page
                  #so below we created DashboardPage object and return it
                  #In dashboard class it will catch the returned dashboardpage object and proceed
                  #You cant do this type of object creation everywhere
                  #Only if you know that user is going to a new page
                  #then only you can creat object of that new page, this is POM, Page Object Model
                  #This'll reduce object creation many times.
        dashboardPage = DashboardPage(self.page)
        return dashboardPage