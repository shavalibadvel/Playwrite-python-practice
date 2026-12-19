from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class LoginPage(BasePage):
    EMAIL = '[data-test="email"]'
    PASSWORD = '[data-test="password"]'
    SUBMIT = '[data-test="login-submit"]'

    def open(self):
        self.page.goto("/auth/login")

    def login(self, email: str, password: str):
        self.page.fill(self.EMAIL, email)
        self.page.fill(self.PASSWORD, password)
        self.page.click(self.SUBMIT)

    def expect_logged_in(self):
        expect(self.page.locator('[data-test="nav-menu"]')).to_be_visible()