@ui @smoke
Feature: Checkout

  Scenario: Complete an order
    Given I am logged in as a standard user
    When I add "Sauce Labs Backpack" to the cart
    And I check out as "Test" "User" "400001"
    Then I see the message "Thank you for your order!"