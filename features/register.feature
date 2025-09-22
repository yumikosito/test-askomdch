Feature: User Registration
  As a visitor
  I want to register a new account
  So that I can manage my account access

  Background:
      Given I am on the Account page

  Scenario: Successful user registration
    When I enter valid registration details
    Then I should be redirected to the profile page

  Scenario Outline: Register with used credentials
    When I register with "<username>" as username
    And I register with "<email>" as email
    And I register with "Pass123" as password
    Then I should see an error message "<message>"
    And I should remain on the login/register page

    Examples:
      | username    | email              | message                                     |
      | testuser12  | testtest1@test.com | already registered with that username.      |
      | testTest123 | user@example.com   | already registered with your email address. |
      | testuser12  | user@example.com   | already registered with your email address. |
    
  Scenario Outline: Register with empty inputs
    When I leave empty the "<type>" input "<credential>"
    Then I should see an error message "<message>"

      Examples:
      | type     | credential | message                                |
      | register | username   | Please enter a valid account username. |
      | register | email      | Please provide a valid email address.  |
      | register | password   | Please enter an account password.      |
      | register | all        | Please provide a valid email address.  |

  
  
 