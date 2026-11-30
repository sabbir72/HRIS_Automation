from pages.login_page import LoginPage


def test_google_login(page, browser_context):

    login = LoginPage(page, browser_context)

    # Step 1: Open Workforce
    login.open_login_page()

    # Step 2: Check Existing Session
    if login.is_dashboard_visible():

        print("\nExisting login session detected.")

        login.verify_dashboard()

        print("\nTEST PASSED: Existing session is valid.")

        return

    # Step 3: Verify Login Page
    login.verify_login_page()

    # Step 4: Click Google Login
    login.click_google_login()

    # Step 5: Complete Google authentication manually
    print("\nComplete Google authentication in browser.")

    # Step 6: Verify Dashboard
    login.wait_for_login_success()

    print("\nTEST PASSED: Google Login Successful.")
    # hello bd2026
