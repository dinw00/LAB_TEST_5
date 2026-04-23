"""Базовый Page Object с вспомогательными методами."""
from __future__ import annotations

import os
import time
from datetime import datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SCREENSHOT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "screenshots",
)


class BasePage:
    """Общие действия, доступные всем страницам."""

    DEFAULT_TIMEOUT = 10

    def __init__(self, driver: WebDriver, base_url: str = "") -> None:
        self.driver = driver
        self.base_url = base_url

    # ------------------------------------------------------------ navigate
    def open(self, path: str = "") -> None:
        self.driver.get(self.base_url + path)

    # ------------------------------------------------------------ waiting
    def wait_for(self, locator: tuple[str, str], timeout: int | None = None) -> WebElement:
        return WebDriverWait(self.driver, timeout or self.DEFAULT_TIMEOUT).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_clickable(self, locator: tuple[str, str], timeout: int | None = None) -> WebElement:
        return WebDriverWait(self.driver, timeout or self.DEFAULT_TIMEOUT).until(
            EC.element_to_be_clickable(locator)
        )

    # ------------------------------------------------------------ actions
    def fill(self, locator: tuple[str, str], value: str) -> None:
        """Заполнить поле ввода (предварительно очистить)."""
        element = self.wait_for(locator)
        element.clear()
        element.send_keys(value)

    def click(self, locator: tuple[str, str]) -> None:
        self.wait_clickable(locator).click()

    def text_of(self, locator: tuple[str, str]) -> str:
        return self.wait_for(locator).text

    def is_visible(self, locator: tuple[str, str], timeout: int = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    # ------------------------------------------------------------ scroll
    def scroll_to(self, locator: tuple[str, str]) -> None:
        """Прокрутить страницу к элементу по локатору."""
        element = self.driver.find_element(*locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior:'instant', block:'center'});",
            element,
        )
        time.sleep(0.2)  # короткая пауза для рендера

    # ------------------------------------------------------------ screenshot
    def screenshot(self, name: str) -> str:
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = os.path.join(SCREENSHOT_DIR, f"{ts}_{name}.png")
        self.driver.save_screenshot(path)
        return path
