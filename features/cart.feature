Feature: Shopping Cart Management
  As a user
  I want to manage my shopping cart
  So that I can purchase multiple products

Background:
  Given I am on the Store page

  Scenario Outline: Add item to cart
    When I add the "<product>" to the cart
    And I view the cart page
    Then the "<product>" should be added to my cart

    Examples:
      | product           |
      | Anchor bracelet   | 
      | Blue denim shorts |

  Scenario: Remove item from cart
    Given I have items in my shopping cart
    When I view the cart page
    And I remove an item
    Then the item should be removed from the cart

  Scenario: Update item quantity in cart
    Given I have items in my shopping cart
    And I am on the cart page
    And I have an item with quantity "1" in my cart
    When I change the quantity to "3"
    And I update the cart
    Then the item quantity should be updated to "3"
    And the subtotal should equal the sum of all item prices

  Scenario: Verify price calculations
    Given I have items in my shopping cart
    When I view the cart page
    Then the subtotal should equal the sum of all item prices