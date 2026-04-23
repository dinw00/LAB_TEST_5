"""Page Object страницы корзины и страниц оформления заказа."""
from __future__ import annotations

from selenium.webdriver.common.by import By

from .base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def items_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)


class CheckoutInfoPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")

    def fill_info(self, first: str, last: str, zip_code: str) -> None:
        self.fill(self.FIRST_NAME, first)
        self.fill(self.LAST_NAME, last)
        self.fill(self.POSTAL_CODE, zip_code)
        self.click(self.CONTINUE_BUTTON)


class CheckoutOverviewPage(BasePage):
    FINISH_BUTTON = (By.ID, "finish")
    SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")

    def finish(self) -> None:
        self.click(self.FINISH_BUTTON)


class CheckoutCompletePage(BasePage):
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    BACK_HOME = (By.ID, "back-to-products")

    def header_text(self) -> str:
        return self.text_of(self.COMPLETE_HEADER)
