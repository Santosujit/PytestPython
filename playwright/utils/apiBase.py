from playwright.sync_api import Playwright

ordersPayLoad = {"orders": [{"country": "India", "productOrderedId": "6581ca399fd99c85e8ee7f45"}]}


class APIUtils:

    def getToken(self, playwright: Playwright):  #this method brings the token after log in at run time

        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
                                             #Base URL or Server URL=https://rahulshettyacademy.com
                   #Inside the above BaseURL, there are many API Calls or Resource, one being /api/ecom/auth/login
                   #/api/ecom/auth/login ---> This is the resource I am targetting, Log in resource this is
                   #As shown below in the Post Call, I will pass the Payload for login
                   #api_request_context is a local variable, scope is inside the function.
        response = api_request_context.post("/api/ecom/auth/login",   #Logging in here
                                            data={"userEmail":"rahulshetty@gmail.com", "userPassword": "Iamking@000"})
        assert response.ok   #ok is a method,if it returns 200, it will be true.Log in successful
        print(response.json())   #we will be getting the resposne after log in in network tab, print here at run time
        responseBody = response.json()   #that response in network tab is a dictionary, key-value format
        return responseBody["token"]     #so we provided the key as token, it 'll return the value of the key

    def createOrder(self, playwright: Playwright):  #we are creating an order through API
                                                #we are logging in, adding a product, and checking our, creating an order
        token = self.getToken(playwright)   #here we r calling another method of same class from a method using self
                                            #same playwright instance we are pssing as this method needs an argument
                                                #single playwright instance is used in both API and UI

        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
                               #hover over post() method, thats all we are passing below
                               #"Content-Type": "application/json" because response will come in Json we want
        #Post() call response we are storing in response variable
        response = api_request_context.post("/api/ecom/order/create-order",
                                            data=ordersPayLoad,
                                            headers={"Authorization": token,
                                                     "Content-Type": "application/json"
                                                     })
        print(response.json())  #response.json() will bring Response in JSON containing Order ID that we want
        response_body = response.json()
        orderId = response_body["orders"][0]  #here response_body is a dictionary
                            #response_body["orders"] is giving me a List having one element thats the order id
                           #So response_body["orders"][0], as we have added one product
                          #If we had added two or three products, then this List wud v 3 elements
        return orderId
