Feature: User Authentication
  As a user
  I want to manage my account access
  So that I can use the platform securely

  Background:
      Given I am on the Account page


  Scenario Outline: Login with empty inputs
    When I leave empty the "<type>" input "<credential>"
    Then I should see an error message "<message>"

      Examples:
      | type  | credential | message                      | 
      | login | username   | Username is required.        |
      | login | password   | The password field is empty. |
      | login | all        | Username is required.        |



  Scenario Outline: Login with invalid credentials
    When I enter "<username>" as username or email
    And I enter "<password>" as password
    Then I should see an error message "<message>"
    And I should remain on the login/register page

    Examples:
      | username          | password        | message                     |
      | testuser12        | invalidPass123! | Lost your password          |
      | testuser1000      | ValidPass123!   | not registered on this site |
      | user1@example.com | ValidPass123!   | Unknown email address       |

  Scenario Outline: Password valid reset request
    When I click on "Forgot Password" link
    And I try to recover password with "<recover>" as username or email
    Then I should see a message "Password reset email has been sent."

     Examples:
      | recover          |
      | testuser12       |
      | user@example.com |


  Scenario Outline: Password invalid reset request
    When I click on "Forgot Password" link
    And I try to recover password with "<recover>" as username or email
    Then I should see an error message "<message>"

     Examples:
      | recover                  |  message                            |
      | testuser1000             | Invalid username or email.          |
      | testuser1000@example.com | Invalid username or email.          |
      | <empty>                  |  Enter a username or email address. |

  Scenario: Successful login with valid credentials
    When I enter "user@example.com" as username or email
    And I enter "ValidPass123!" as password
    Then I should be redirected to the profile page
  

  Scenario: Successful logout
    Given I am logged in
    When I click on "Log out"
    Then I should be redirected to the Account page
  
 