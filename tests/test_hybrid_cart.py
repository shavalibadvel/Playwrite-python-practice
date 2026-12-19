from api.auth_client import AuthClient
from pages.home_page import HomePage

def test_api_login_then_ui_add_to_cart(page):
    # API layer: fetch token (confirms backend auth works)
    token = AuthClient().get_token(
        "customer@practicesoftwaretesting.com", "welcome01"
    )
    assert token

    # UI layer: search and add to cart as guest
    home = HomePage(page)
    home.open()
    home.search("pliers")
    home.expect_products_visible(1)
    home.add_first_product_to_cart()

    page.goto("/checkout")
    assert "/checkout" in page.url