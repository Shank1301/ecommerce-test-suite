import pytest
import os
from dotenv import load_dotenv
from playwright.sync_api import Page, BrowserContext

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
USERNAME = os.getenv("TEST_USERNAME", "standard_user")
PASSWORD = os.getenv("PASSWORD", "secret_sauce")


# ── Browser config ──────────────────────────────────────────────
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "record_video_dir": "allure-results/videos",
    }


# ── Logged-in page fixture ───────────────────────────────────────
@pytest.fixture
def logged_in_page(page: Page) -> Page:
    """Returns a page already logged into SauceDemo."""
    page.goto(BASE_URL)
    page.fill("#user-name", USERNAME)
    page.fill("#password", PASSWORD)
    page.click("#login-button")
    page.wait_for_url("**/inventory.html")
    return page


# ── Cart with items fixture ──────────────────────────────────────
@pytest.fixture
def cart_page(logged_in_page: Page) -> Page:
    """Returns a page with 2 items already added to cart."""
    page = logged_in_page
    page.locator(".inventory_item").first.locator("button").click()
    page.locator(".inventory_item").nth(1).locator("button").click()
    page.locator(".shopping_cart_link").click()
    page.wait_for_url("**/cart.html")
    return page


# ── Credentials helper ───────────────────────────────────────────
@pytest.fixture(scope="session")
def credentials():
    return {
        "username": USERNAME,
        "password": PASSWORD,
        "locked_user": os.getenv("LOCKED_USER", "locked_out_user"),
        "problem_user": os.getenv("PROBLEM_USER", "problem_user"),
    }
