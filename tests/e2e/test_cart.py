import allure
from playwright.sync_api import Page, expect
from src.pages.cart_page import CartPage
from src.pages.inventory_page import InventoryPage


@allure.epic("Shopping")
@allure.feature("Cart")
class TestCart:

    @allure.story("View cart")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_cart_shows_added_items(self, cart_page: Page):
        cart = CartPage(cart_page)
        assert cart.get_item_count() == 2

    @allure.story("Remove from cart")
    def test_remove_item_from_cart(self, cart_page: Page):
        cart = CartPage(cart_page)
        cart.remove_item(0)
        assert cart.get_item_count() == 1

    @allure.story("Continue shopping")
    def test_continue_shopping_returns_to_inventory(self, cart_page: Page):
        cart = CartPage(cart_page)
        cart.continue_shopping()
        expect(cart_page).to_have_url("https://www.saucedemo.com/inventory.html")

    @allure.story("Proceed to checkout")
    def test_proceed_to_checkout(self, cart_page: Page):
        cart = CartPage(cart_page)
        cart.proceed_to_checkout()
        expect(cart_page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
