from pytest_bdd import given, when, then
from pages.home_page import HomePage

@given("I am on the home page")
def open_home(page):
    HomePage(page).open()

@when('I search for "pliers"')
def search_pliers(page):
    HomePage(page).search("pliers")

@when('I search for "zzz_nonexistent_xyz"')
def search_none(page):
    HomePage(page).search("zzz_nonexistent_xyz")

@then('I should see "Searched for: pliers"')
def verify_pliers(page):
    HomePage(page).expect_search_result("pliers")

@then('I should see "Searched for: zzz_nonexistent_xyz"')
def verify_none(page):
    HomePage(page).expect_search_result("zzz_nonexistent_xyz")

@then("product cards should be visible")
def verify_cards(page):
    HomePage(page).expect_products_visible(1)