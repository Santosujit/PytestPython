from asyncio import wait
from time import time
from turtledemo.clock import clockface

import pytest
from playwright.sync_api import Page, expect


def test_UIValidationDynamicScript(page: Page):
    #After Log in User wants to add two products into the cart
    #One product is iPhone and other being Nokia Phone
    #when I inspect there are 4 components having tagName common app-card

    #Sign-in Code
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()

    iPhoneProduct = page.locator("app-card").filter(has_text="iphone X")
           #iPhoneProduct is the iPhone component returned
           #page.locator() searches the entire page
           #iPhoneProduct.locator() seacrhes inside the component where iPhone is present
    iPhoneProduct.get_by_role("button").click()

    nokiaProduct = page.locator("app-card").filter(has_text="Nokia Edge")
    # nokiaProduct is the component containing Nokia returned
    # page.locator() searches the entire page
    # nokiaProduct.locator() seacrhes inside the component where nokiaProduct is present
    nokiaProduct.get_by_role("button").click()

    #So Now two products got added to cart
    #Now check the cart whether there are 2 items there or not

    page.get_by_text("Checkout").click() #it is finding partial text also like checkout
    expect(page.locator(".media-body")).to_have_count(2)

    page.wait_for_timeout(5000)

def test_childWindowHandler(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
      #Log into above page and click on hyperlink
      #Free Access to InterviewQues/ResumeAssistance/Material
      #then print the red letter sentence
      #and find out whether mentor@rahulshettyacademy.com is present or not

    with page.expect_popup() as new_pageInfo:
           #we are writing above closure
           #It's a listener,
           #it'll listen to all events of pop up or new tab or new window opening
           #it will listen to new page pop-up event and store it in new_pageInfo object
           page.get_by_role("link", name="Free Access to InterviewQues/").click()
           childPage = new_pageInfo.value
           text = childPage.locator(".red").text_content()
           print(text)
           # childPage.wait_for_timeout(5000)

           # Please email us at  mentor @ rahulshettyacademy.com with below template to receive response
           #I want to compare the E-mail whether its mentor @ rahulshettyacademy.com or not
           #1st split on at, 0-->Please email us 1-->  mentor @ rahulshettyacademy.com with below template to receive response
           #then trim it or strip it, trailing and eneding spaces will be removed
           #then split on space ,0-->mentor@rahulshettyacademy.com
                                 # ?1-->with below template to receive response

           words=text.split("at")
           email=words[1].strip().split(" ")[0]
           assert email == "mentor@rahulshettyacademy.com"