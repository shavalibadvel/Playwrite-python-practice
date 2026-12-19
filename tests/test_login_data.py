import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("email,password", [
    ("customer@practicesoftwaretesting.com", "welcome01"),
    ("admin@practicesoftwaretesting.com", "welcome01"),
])
def test_login_with_default_accounts(page, email, password):
    login = LoginPage(page)
    login.open()
    login.login(email, password)
    login.expect_logged_in()