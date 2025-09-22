Feature: Checkout Process
  As a user
  I want to complete my purchase
  So that I can receive my ordered items

Background:
  Given I am on the Account page
  And I am logged in
  And I am on the Store page
  And I have items in my shopping cart
  And I am on the cart page
  And I go to the checkout page
  
  Scenario: Invalid address ZIP validation
    When I enter an invalid zip code "ABCDE"
    Then I should see an error message "is not a valid postcode / ZIP"

  Scenario: Apply invalid coupon code
    When I enter "INVALIDCOUPON" in the coupon field
    Then I should see an error coupon message

  Scenario Outline: Valid checkout
    When I select "<method>" as payment method
    And I enter valid "Billing" address details
    Then the payment method should be accepted
    And I should proceed to order review

    Examples:
        | method                |
        | Direct bank transfer  | 
        | Cash on delivery      |

#Negative test, it doesn't have the option
  Scenario: Select shipping option
    When I select "Standard Shipping (5-7 days)"
    Then the shipping cost should be updated in the order summary
