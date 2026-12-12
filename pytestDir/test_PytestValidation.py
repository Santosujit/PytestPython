#Fixtures
from ctypes.macholib import framework

import pytest

# Fixtures are where eusable code is stored,
# which can be reused accorss all functions
# @pytest.fixture
# If scope is module, It will run once before all functions
# If scope is function, It'll run beofre each function call
# Add test before function name, It('ll turnninto test methiod
# If you define python file in class format
# Then u give scope=class, where fixture will run once per class
# If file is having no class and only functions
# Then you give scope=module, It will run only once
# scope="module"-->fixture runs once per module
# scope="class"-->fixture runs once per class
# scope="function"-->fixture runs before each function
# scope="session"-->fixture runs once for each execution
#session fixture will run when ran entire files in that directory
#if you run only individual classes then Python has no idea where the session fixture is
# suppose u v 35 files in ur framework
# and u ran once, then fixture will run once for all 35 files
# 35 files will use same browser if fixture has browser code

#First it'll search the fixture in the same file, then it will go to conftest file
# So all reusable code you can put in conftest file
# instead of cluttering individual files
#To run multiple python files, You write command pytest in terminal
# It will run all the ptyhton files in that directory
# To show thre print statements also run pytest -set
# Python will identify a function as test function
# if you prefix the name of the function with test
# Python will identify a file as test file
# if you prefix the name of the file with test
#u v 2 pass the fixture name in function for linkage must




@pytest.fixture(scope="module")
def preWork():
    print("I setup module instance")
    return "fail"  #this fixture is returing a string "fail"
                   #it will be catched in function and used


@pytest.fixture(scope="function")
def secondWork():
    print("I setup secondWork instance")
    yield #pause here, go back to test execute that, then come here and exucute
          #tearDown method we don't have to write separately
    print("tear down validation")


@pytest.mark.smoke  #the below method will be run when user runs command smoke
def test_initialCheck(preWork, secondWork):#preWork this linkage is must
    print("This is first test")
    assert preWork == "fail"  #assertion syntax is like this in Playwright

#As shown above prework is a fixture, when you call a fixture
#It not only executes the fixture, but if that fixture
#passes some values, the fixture variable declared
#in the function catches it too
#even fixture variable can catch data passed from fixture
#data driven testing


@pytest.mark.skip #this method will be skipped, as its marked as skipped
def test_SecondCheck(preSetupWork, secondWork):
    print("This is Second test")