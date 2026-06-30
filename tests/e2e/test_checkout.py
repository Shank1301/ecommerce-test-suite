import allure
from playwright.sync_api import Page, expect
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage


@allure.epic("Shopping")
@allure.feature("Checkout & Payment")
class TestCheckout:

    def _go_to_checkout(self, cart_page: Page) -> Page:
        CartPage(cart_page).proceed_to_checkout()
        return cart_page

    @allure.story("Complete order")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_full_checkout_flow(self, cart_page: Page):
        page = self._go_to_checkout(cart_page)
        checkout = CheckoutPage(page)

        checkout.fill_info("John", "Doe", "560001")
        checkout.continue_checkout()
        expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")

        checkout.finish_order()
        expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
        assert checkout.is_order_complete()
        assert "Thank you" in checkout.get_confirmation_message()

    @allure.story("Order summary")
    def test_order_total_is_displayed(self, cart_page: Page):
        page = self._go_to_checkout(cart_page)
        checkout = CheckoutPage(page)
        checkout.fill_info("Jane", "Smith", "100001")
        checkout.continue_checkout()
        total = checkout.get_total()
        assert "$" in total

    @allure.story("Validation")
    def test_checkout_requires_first_name(self, cart_page: Page):
        page = self._go_to_checkout(cart_page)
        checkout = CheckoutPage(page)
        checkout.fill_info("", "Doe", "560001")
        checkout.continue_checkout()
        assert "First Name is required" in checkout.get_error()

    @allure.story("Validation")
    def test_checkout_requires_postal_code(self, cart_page: Page):
        page = self._go_to_checkout(cart_page)
        checkout = CheckoutPage(page)
        checkout.fill_info("John", "Doe", "")
        checkout.continue_checkout()
        assert "Postal Code is required" in checkout.get_error()

    @allure.story("Cancel order")
    def test_cancel_returns_to_inventory(self, cart_page: Page):
        page = self._go_to_checkout(cart_page)
        CheckoutPage(page).cancel()
        expect(page).to_have_url("https://www.saucedemo.com/cart.html")
