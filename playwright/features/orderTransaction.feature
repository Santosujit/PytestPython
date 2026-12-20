Feature: Order Transaction
    Tests related to Order Transactions


  Scenario Outline: Verify Order success message shown in details page
    Given place the item order with <username> and <password>
    And the user is on landing page
    When I login to portal with <username> and <password>
    And navigate to orders page
    And select the orderId
    Then order message is successfully displayed
    Examples:
      | username                | password    |
      | w.mohanty@gmail.com   | RahulShettyrocks$2026 |

    #Feature, then there may be multiple scenarios or test cases
    #Scenario is diff and Scenario Outline is diff
    #Scenario Outline when You want to send Data from this Feature file or test case
    #Given, next line is And, meaning its Given only but instead of writing two Given we write And
    #When,follows the actions user or u r taking
    #Then, this is the validation
    #Example section is the test data secion
    #<username> its a variable, value from Example section'll come and fall upon this variable
