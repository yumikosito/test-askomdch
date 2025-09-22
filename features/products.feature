Feature: Product Details & Information
  As a user
  I want to view detailed product information
  So that I can make informed purchasing decisions

Background:
  Given I am on the Store page
  And I click on a product named "Anchor Bracelet"

  Scenario: View product details
    Then I should be on the product details page and see the product name "Anchor Bracelet"
    And I should see the product description
    And I should see product images

  Scenario: See customer reviews
    When I go to the reviews section
    Then I should see customer reviews if available

#Negative test, it doesnt have the option
  Scenario: Product size variants
    Then I should see a size selection dropdown
    And I should see size variant options

#Negative test, it doesnt have the option
  Scenario: Product color variants
    Then I should see a color selection option

#Negative test, it doesnt have the option
  Scenario: Product stock information display
    Then I should see stock availability information

#Fails sometimes, it depends of the response of the website
  Scenario: Publish a valid new review
    When I go to the reviews section
    And I fill the form for a new review with valid options
    Then I should see the comment published

  Scenario Outline: Publish a invalid new review
    When I go to the reviews section
    And I leave the new review form "<field>" empty
    Then I should see a browser validation error for "<field>"

     Examples:
      | field   | 
      | stars   | 
      | comment | 
      | name    | 
      | email   | 
      | all     | 
