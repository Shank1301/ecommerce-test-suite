from playwright.sync_api import Page
from src.pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME   = "[data-test='firstName']"
    LAST_NAME    = "[data-test='lastName']"
    POSTAL_CODE  = "[data-test='postalCode']"
    CONTINUE_BTN = "[data-test='continue']"
    FINISH_BTN   = "[data-test='finish']"
    CANCEL_BTN   = "[data-test='cancel']"
    SUMMARY_TOTAL = ".summary_total_label"
    COMPLETE_HEADER = ".complete-header"
    ERROR_MESSAGE = "[data-test='error']"

    def __init__(self, page: Page):
        super().__init__(page)

    def fill_info(self, first: str, last: str, zip_code: str):
        self.page.fill(self.FIRST_NAME, first)
        self.page.fill(self.LAST_NAME, last)
        self.page.fill(self.POSTAL_CODE, zip_code)

    def continue_checkout(self):
        self.page.locator(self.CONTINUE_BTN).click()

    def finish_order(self):
        self.page.locator(self.FINISH_BTN).click()

    def cancel(self):
        self.page.locator(self.CANCEL_BTN).click()

    def get_total(self) -> str:
        return self.page.locator(self.SUMMARY_TOTAL).inner_text()

    def get_confirmation_message(self) -> str:
        return self.page.locator(self.COMPLETE_HEADER).inner_text()

    def is_order_complete(self) -> bool:
        return self.page.locator(self.COMPLETE_HEADER).is_visible()

    def get_error(self) -> str:
        return self.page.locator(self.ERROR_MESSAGE).inner_text()
