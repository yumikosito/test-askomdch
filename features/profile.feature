Feature: User Account Management
  As a user
  I want to manage my account information
  So that my profile stays current and checkout is efficient

Background:
    Given I am on the Account page
    And I am logged in

#Negative test the first time, it doesn't save if you don't have First and Last name
  Scenario Outline: Failed update profile information
    Given I am on the Account details page
    When I update "<input>" to "<change>"
    Then I should see a success message "Account details changed successfully."
    And my profile should display the updated information with the "<input>" "<change>"

     Examples:
        | input         | change               | 
        | First name    | Test1                | 
        | Last name     | LastName2            | 
        | Display name  | Testuser123          | 
        | Email address | userTest@example.com |

  Scenario Outline: Update profile information successfully
    Given I am on the Account details page
    And I updated the First and Last name for the first time
    When I update "<input>" to "<change>"
    Then I should see a success message "Account details changed successfully."
    And my profile should display the updated information with the "<input>" "<change>"

     Examples:
        | input         | change                    |
        | First name    | Test1                     | 
        | Last name     | LastName2                 | 
        | Display name  | Testuser12134               | 
        | Email address | userTest__507@example.com |
  

#Negative test on Shipping, it doesnt have phone number
  Scenario Outline: Add or Edit a valid address
    Given I am on the Addresses page  
    When I Add/Edit a "<type_address>" address
    And I enter valid "<type_address>" address details
    Then the new address should be added to my "<type_address>" address
    And I should see a success message "Address changed successfully"

     Examples:
        | type_address |
        | Billing      | 
        | Shipping     |



#Negative test, it doesn't have the option
  Scenario Outline: Delete saved address
    Given I am on the Addresses page 
    And I have a saved "<type_address>" address
    When I delete the "<type_address>" address
    Then the "<type_address>" address should be removed from my address book
    And I should see a success message "Address deleted successfully"

    Examples:
        | type_address |
        | Billing      | 
        | Shipping     |

#Negative test, it doesn't have the option
  Scenario: Save payment method
    Given I am on the payment methods page
    When I Add a Payment Method
    And I save a valid card
    Then I should see the last 4 digits of the card in my saved methods

#Negative test, it doesn't have the option
  Scenario: Update email preferences
    Given I am on the email preferences page
    When I change my email preferences
    Then I should see a success message "Email preferences updated"