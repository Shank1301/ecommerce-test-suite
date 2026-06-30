from playwright.sync_api import Page
from src.pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS      = ".cart_item"
    CHECKOUT_BUTTON = "[data-test='checkout']"
    CONTINUE_BUTTON = "[data-test='continue-shopping']"
    REMOVE_BUTTON   = "[data-test^='remove']"

    def __init__(self, page: Page):
        super().__init__(page)

    def get_item_count(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()

    def get_item_names(self) -> list[str]:
        return self.page.locator(".inventory_item_name").all_inner_texts()

    def remove_item(self, index: int = 0):
        self.page.locator(self.REMOVE_BUTTON).nth(index).click()

    def proceed_to_checkout(self):
        self.page.locator(self.CHECKOUT_BUTTON).click()

    def continue_shopping(self):
        self.page.locator(self.CONTINUE_BUTTON).click()
