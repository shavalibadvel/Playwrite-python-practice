Feature: Product search
  Scenario: Search for pliers shows matching products
    Given I am on the home page
    When I search for "pliers"
    Then I should see "Searched for: pliers"
    And product cards should be visible

  Scenario: Search for a non-existent term
    Given I am on the home page
    When I search for "zzz_nonexistent_xyz"
    Then I should see "Searched for: zzz_nonexistent_xyz"