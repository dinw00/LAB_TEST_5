"""Дымовое тестирование веб-сервиса https://www.saucedemo.com/

Запуск:
    python run_smoke.py

Набор покрывает наиболее важные пользовательские сценарии:
авторизацию, каталог, корзину, оформление заказа и выход из аккаунта.
В процессе:
    — заполняются поля ввода (логин, пароль, форма оформления);
    — нажимаются кнопки (Login, Add to cart, Checkout, Finish, Logout);
    — выполняется скролл страницы по локатору;
    — сохраняются скриншоты в каталоге screenshots/.
"""
from __future__ import annotations

import os
import sys
import unittest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import (
    CartPage,
    CheckoutInfoPage,
    CheckoutOverviewPage,
    CheckoutCompletePage,
)

HEADLESS = os.environ.get("HEADLESS", "1") == "1"
VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"


def _build_driver():
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)


class SmokeTestSauceDemo(unittest.TestCase):
    """Набор дымовых тестов Sauce Demo."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.driver = _build_driver()
        cls.driver.implicitly_wait(5)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.driver.quit()

    # -------------------------------------------------------- auth flow
    def test_tc_web_01_login_page_loads(self):
        """TC-WEB-01: страница логина открывается и содержит лого."""
        page = LoginPage(self.driver)
        page.open()
        self.assertTrue(page.is_visible(page.LOGO))
        page.screenshot("01_login_page")

    def test_tc_web_02_login_invalid_credentials(self):
        """TC-WEB-02: вход с неверными данными показывает ошибку."""
        page = LoginPage(self.driver)
        page.open()
        page.login("wrong_user", "wrong_password")
        self.assertIn("Username and password", page.error_text())
        page.screenshot("02_login_invalid")

    def test_tc_web_03_login_locked_user(self):
        """TC-WEB-03: заблокированный пользователь получает ошибку."""
        page = LoginPage(self.driver)
        page.open()
        page.login("locked_out_user", VALID_PASSWORD)
        self.assertIn("locked out", page.error_text())
        page.screenshot("03_login_locked")

    def test_tc_web_04_login_success(self):
        """TC-WEB-04: успешный вход открывает страницу Products."""
        login = LoginPage(self.driver)
        login.open()
        login.login(VALID_USER, VALID_PASSWORD)
        inventory = InventoryPage(self.driver)
        self.assertEqual(inventory.header_text(), "Products")
        inventory.screenshot("04_inventory")

    # --------------------------------------------------------- catalog
    def test_tc_web_05_inventory_has_six_items(self):
        """TC-WEB-05: в каталоге отображается 6 товаров."""
        inventory = InventoryPage(self.driver)
        self.assertEqual(inventory.items_count(), 6)

    def test_tc_web_06_scroll_to_footer(self):
        """TC-WEB-06: скролл страницы по локатору футера (.footer)."""
        inventory = InventoryPage(self.driver)
        inventory.scroll_to(inventory.FOOTER)
        self.assertTrue(inventory.is_visible(inventory.FOOTER))
        inventory.screenshot("06_scroll_footer")

    def test_tc_web_07_sort_price_low_to_high(self):
        """TC-WEB-07: сортировка каталога по цене (возрастание)."""
        inventory = InventoryPage(self.driver)
        inventory.sort_by("Price (low to high)")
        self.assertEqual(inventory.first_product_price(), "$7.99")
        inventory.screenshot("07_sort_price")

    # ---------------------------------------------------------- cart
    def test_tc_web_08_add_to_cart(self):
        """TC-WEB-08: добавление товара в корзину обновляет счётчик."""
        inventory = InventoryPage(self.driver)
        inventory.add_to_cart("Sauce Labs Backpack")
        self.assertEqual(inventory.cart_badge_value(), "1")
        inventory.screenshot("08_add_to_cart")

    def test_tc_web_09_remove_from_cart(self):
        """TC-WEB-09: удаление товара из каталога обнуляет счётчик."""
        inventory = InventoryPage(self.driver)
        inventory.remove_from_cart("Sauce Labs Backpack")
        self.assertEqual(inventory.cart_badge_value(), "0")

    # ----------------------------------------------- checkout flow
    def test_tc_web_10_checkout_full_flow(self):
        """TC-WEB-10: сквозное оформление заказа."""
        inventory = InventoryPage(self.driver)
        inventory.add_to_cart("Sauce Labs Bike Light")
        inventory.open_cart()

        cart = CartPage(self.driver)
        self.assertEqual(cart.items_count(), 1)
        cart.checkout()

        info = CheckoutInfoPage(self.driver)
        info.fill_info("Ivan", "Ivanov", "123456")

        overview = CheckoutOverviewPage(self.driver)
        overview.scroll_to(overview.FINISH_BUTTON)
        overview.screenshot("10a_checkout_overview")
        overview.finish()

        complete = CheckoutCompletePage(self.driver)
        self.assertEqual(complete.header_text().lower(),
                         "thank you for your order!")
        complete.screenshot("10b_checkout_complete")

    # -------------------------------------------------------- logout
    def test_tc_web_11_logout(self):
        """TC-WEB-11: выход из аккаунта возвращает на страницу логина."""
        self.driver.get("https://www.saucedemo.com/inventory.html")
        inventory = InventoryPage(self.driver)
        inventory.logout()
        login = LoginPage(self.driver)
        self.assertTrue(login.is_visible(login.LOGO))
        login.screenshot("11_logout")


if __name__ == "__main__":
    unittest.main()
