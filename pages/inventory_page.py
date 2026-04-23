"""Page Object страницы каталога товаров."""
from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from .base_page import BasePage


class InventoryPage(BasePage):
    HEADER = (By.CLASS_NAME, "title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    BURGER_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    FOOTER = (By.CLASS_NAME, "footer")

    def header_text(self) -> str:
        return self.text_of(self.HEADER)

    def items_count(self) -> int:
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))

    def sort_by(self, visible_text: str) -> None:
        element = self.wait_for(self.SORT_DROPDOWN)
        Select(element).select_by_visible_text(visible_text)

    def first_product_price(self) -> str:
        locator = (By.CLASS_NAME, "inventory_item_price")
        return self.driver.find_elements(*locator)[0].text

    def add_to_cart(self, item_name: str) -> None:
        """Добавить товар в корзину по его названию."""
        button_locator = (
            By.XPATH,
            f"//div[@class='inventory_item_name ' and text()='{item_name}']"
            "/ancestor::div[@class='inventory_item']"
            "//button[contains(@id,'add-to-cart')]",
        )
        self.click(button_locator)

    def remove_from_cart(self, item_name: str) -> None:
        button_locator = (
            By.XPATH,
            f"//div[@class='inventory_item_name ' and text()='{item_name}']"
            "/ancestor::div[@class='inventory_item']"
            "//button[contains(@id,'remove')]",
        )
        self.click(button_locator)

    def cart_badge_value(self) -> str:
        if not self.is_visible(self.CART_BADGE):
            return "0"
        return self.text_of(self.CART_BADGE)

    def open_cart(self) -> None:
        self.click(self.CART_LINK)

    def logout(self) -> None:
        self.click(self.BURGER_BUTTON)
        self.click(self.LOGOUT_LINK)
