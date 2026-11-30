import time

from playwright.sync_api import (
    Page,
    BrowserContext,
    expect
)

from config.settings import BASE_URL, TIMEOUT, LOGIN_TIMEOUT


class LoginPage:

    def __init__(self, page: Page, context: BrowserContext):

        self.page = page
        self.context = context

        # Login locators
        self.employee_login_text = page.get_by_text(
            "Employee Login",
            exact=True
        )

        self.google_login_button = page.get_by_role(
            "button",
            name="Sign in with Google"
        )

        # Dashboard locators
        self.dashboard_link = page.get_by_role(
            "link",
            name="Dashboard"
        )

        self.dashboard_heading = page.get_by_role(
            "heading",
            name="Attendance Overview"
        )

    # Open Login Page
    def open_login_page(self):

        print("\nOpening CarryBee Workforce...")

        self.page.goto(
            BASE_URL,
            wait_until="domcontentloaded"
        )

        print(f"Current URL: {self.page.url}")

    # Check existing authenticated session
    def is_dashboard_visible(self):

        try:
            self.dashboard_heading.wait_for(
                state="visible",
                timeout=5000
            )

            return True

        except Exception:
            return False

    # Verify Login Page
    def verify_login_page(self):

        print("\nVerifying Login Page...")

        expect(
            self.employee_login_text
        ).to_be_visible(timeout=TIMEOUT)

        expect(
            self.google_login_button
        ).to_be_visible(timeout=TIMEOUT)

        print("Login page verified.")

    # Click Google Login
    def click_google_login(self):

        print("\nClicking Google Login...")

        self.google_login_button.click()

        print("Google authentication initiated.")

    # Verify Dashboard
    def verify_dashboard(self):

        print("\nVerifying Dashboard...")

        expect(
            self.dashboard_heading
        ).to_be_visible(timeout=TIMEOUT)

        expect(
            self.dashboard_link
        ).to_be_visible(timeout=TIMEOUT)

        print("Dashboard heading verified.")
        print("Dashboard navigation verified.")

        print(f"Authenticated URL: {self.page.url}")

        return True

    # Wait for Google Authentication
    def wait_for_login_success(self):

        print("\nWaiting for Google authentication...")

        start_time = time.monotonic()

        while time.monotonic() - start_time < LOGIN_TIMEOUT / 1000:

            for browser_page in self.context.pages:

                if browser_page.is_closed():
                    continue

                if "stage-workforce.cbee.io" not in browser_page.url:
                    continue

                try:
                    heading = browser_page.get_by_role(
                        "heading",
                        name="Attendance Overview"
                    )

                    if heading.is_visible():

                        self.page = browser_page

                        print("Google authentication successful!")

                        return self.verify_dashboard()

                except Exception:
                    continue

            time.sleep(1)

        raise AssertionError(
            "Dashboard not detected after Google authentication."
        )