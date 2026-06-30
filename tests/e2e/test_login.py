import allure
import pytest
from playwright.sync_api import Page, expect
from src.pages.login_page import LoginPage


@allure.epic("Authentication")
@allure.feature("Login")
class TestLogin:

    @allure.story("Valid login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_successful_login(self, page: Page, credentials):
        login = LoginPage(page)
        login.navigate()
        login.login(credentials["username"], credentials["password"])
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    @allure.story("Invalid login")
    @allure.severity(allure.severity_level.NORMAL)
    def test_wrong_password(self, page: Page):
        login = LoginPage(page)
        login.navigate()
        login.login("standard_user", "wrong_password")
        assert login.is_error_visible()
        assert "Username and password do not match" in login.get_error_message()

    @allure.story("Invalid login")
    def test_empty_credentials(self, page: Page):
        login = LoginPage(page)
        login.navigate()
        login.login("", "")
        assert login.is_error_visible()
        assert "Username is required" in login.get_error_message()

    @allure.story("Locked user")
    def test_locked_out_user(self, page: Page, credentials):
        login = LoginPage(page)
        login.navigate()
        login.login(credentials["locked_user"], credentials["password"])
        assert login.is_error_visible()
        assert "locked out" in login.get_error_message()
