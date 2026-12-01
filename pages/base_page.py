from playwright.sync_api import Page, expect

from config.settings import TIMEOUT


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded")

    def is_visible(self, locator, timeout: int = 5000) -> bool:
        try:
            locator.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def verify_visible(self, locator) -> None:
        expect(locator).to_be_visible(timeout=TIMEOUT)
