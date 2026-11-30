import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright


PROJECT_ROOT = Path(__file__).resolve().parent
BROWSER_PROFILE = PROJECT_ROOT / "browser_profile"


@pytest.fixture(scope="function")
def browser_context():

    with sync_playwright() as playwright:

        context = playwright.chromium.launch_persistent_context(
            user_data_dir=str(BROWSER_PROFILE),
            headless=False,
            viewport={
                "width": 1680,
                "height": 950
            }
        )

        context.set_default_timeout(15000)

        yield context

        context.close()


@pytest.fixture(scope="function")
def page(browser_context):

    browser_page = (
        browser_context.pages[0]
        if browser_context.pages
        else browser_context.new_page()
    )

    yield browser_page