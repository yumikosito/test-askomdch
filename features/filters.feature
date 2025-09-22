Feature: Product Search & Discovery
  As a user
  I want to search and filter products
  So that I can find what I need efficiently

Background:
    Given I am on the Store page

  #Handbag fails because it is only one and open the product's details
  Scenario Outline: Search with valid keywords
    When I enter "<product>" in the search bar
    Then I should see search results containing "<product>"

    Examples:
        | product  |
        | jeans    |
        | bracelet |
        | handbag  | 


  Scenario: Search with invalid keywords
    When I enter "xyzabc123456" in the search bar
    Then I should see a message saying "No products found"

  Scenario Outline: Filter products by category
    When I select "<category>" from category filter
    Then all displayed products should belong to "<category>" category

    Examples:
      | category    |
      | Women       |
      | men         |
      | accessories | 

  Scenario Outline: Sort products by price
    When I select "<sort>" from sort dropdown
    Then products should be displayed by "<sort>" 

    Examples:
      | sort               |
      | price low to high  |
      | price high to low  |
      | popularity         | 

  Scenario Outline: Combine multiple filters
    When I select "<category>" from category filter
    And I select "<sort>" from sort dropdown
    Then all displayed products should belong to "<category>" category
    And products should be displayed by "<sort>"

    Examples:
        | category   | sort               |
        | Women      | price low to high  |
        | Men        | price high to low  |
        | Accessories | popularity        | 
