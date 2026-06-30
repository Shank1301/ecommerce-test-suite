from playwright.sync_api import Page
from src.pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE          = ".title"
    ITEMS          = ".inventory_item"
    SORT_DROPDOWN  = ".product_sort_container"
    CART_BADGE     = ".shopping_cart_badge"
    CART_LINK      = ".shopping_cart_link"

    def __init__(self, page: Page):
        super().__init__(page)

    def get_page_title(self) -> str:
        return self.page.locator(self.TITLE).inner_text()

    def get_item_count(self) -> int:
        return self.page.locator(self.ITEMS).count()

    def add_item_to_cart(self, index: int = 0):
        self.page.locator(self.ITEMS).nth(index).locator("button").click()

    def sort_by(self, option: str):
        """Options: 'az', 'za', 'lohi', 'hilo'"""
        self.page.select_option(self.SORT_DROPDOWN, option)

    def get_all_prices(self) -> list[float]:
        prices = self.page.locator(".inventory_item_price").all_inner_texts()
        return [float(p.replace("$", "")) for p in prices]

    def go_to_cart(self):
        self.page.locator(self.CART_LINK).click()

    def get_cart_count(self) -> int:
        badge = self.page.locator(self.CART_BADGE)
        return int(badge.inner_text()) if badge.is_visible() else 0
