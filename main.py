import os
import sys
from datetime import datetime, timedelta
from playwright.sync_api import sync_playwright

def main():
    # Read credentials from environment variables
    visitor_user = os.environ.get("VISITOR_USER")
    visitor_password = os.environ.get("VISITOR_PASSWORD")

    if not visitor_user or not visitor_password:
        print("Error: VISITOR_USER and VISITOR_PASSWORD must be set", file=sys.stderr)
        sys.exit(1)

    # Compute tomorrow's date and use 08:00 as appointment time
    tomorrow = datetime.now() + timedelta(days=1)
    day_for_select = str(tomorrow.day)

    with sync_playwright() as p:
        # Launch browser with container-optimized settings
        browser = p.chromium.launch(
            headless=True,
            args=['--no-sandbox', '--disable-dev-shm-usage']
        )
        page = browser.new_page(locale="en-US")
        page.set_default_timeout(30000)

        try:
            # Login
            page.goto("https://visitor.eforms.jp/qrout/visitor/")
            page.fill("#userId", visitor_user)
            page.fill("#password", visitor_password)
            page.click("html")
            page.get_by_role("button", name="ログイン／Login").click()

            # Request new appointment
            page.get_by_role("link", name="Request new appointment").click()
            page.locator("#btn47").click()
            page.fill("#scheduleNumber", "1")

            # Select tomorrow's date and time 08:00
            page.select_option('select[name="day1"]', day_for_select)
            page.select_option("#hour", "8")
            page.select_option("#minute", "0")

            # Confirm appointment twice
            page.locator("#btn37").click()
            page.locator("#btn37").click()

            # Logout
            page.get_by_role("button", name="Logout").click()

            print("Visitor entry automation completed successfully.")

        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        finally:
            browser.close()

if __name__ == "__main__":
    main()