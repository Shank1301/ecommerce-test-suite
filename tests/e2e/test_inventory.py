import allure
from playwright.sync_api import Page, expect
from src.pages.inventory_page import InventoryPage


@allure.epic("Shopping")
@allure.feature("Product Catalogue")
class TestInventory:

    @allure.story("Browse products")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_products_are_listed(self, logged_in_page: Page):
        inventory = InventoryPage(logged_in_page)
        assert inventory.get_item_count() == 6

    @allure.story("Add to cart")
    def test_add_item_to_cart(self, logged_in_page: Page):
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart(0)
        assert inventory.get_cart_count() == 1

    @allure.story("Add to cart")
    def test_add_multiple_items(self, logged_in_page: Page):
        inventory = InventoryPage(logged_in_page)
        inventory.add_item_to_cart(0)
        inventory.add_item_to_cart(1)
        assert inventory.get_cart_count() == 2

    @allure.story("Sort products")
    def test_sort_price_low_to_high(self, logged_in_page: Page):
        inventory = InventoryPage(logged_in_page)
        inventory.sort_by("lohi")
        prices = inventory.get_all_prices()
        assert prices == sorted(prices)

    @allure.story("Sort products")
    def test_sort_price_high_to_low(self, logged_in_page: Page):
        inventory = InventoryPage(logged_in_page)
        inventory.sort_by("hilo")
        prices = inventory.get_all_prices()
        assert prices == sorted(prices, reverse=True)
