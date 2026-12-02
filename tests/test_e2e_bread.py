from playwright.sync_api import sync_playwright


def test_e2e_full_bread_positive_and_negative(live_server):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        page.goto(f"{live_server}/dashboard")
        page.wait_for_url("**/login")

        page.fill("#username", "nonexistent_user")
        page.fill("#password", "WrongPass123")
        page.click("#login-submit")
        page.wait_for_selector("#alert-box:not(.hidden)")
        assert "Invalid" in page.inner_text("#alert-box")

        page.goto(f"{live_server}/register")
        page.fill("#username", "e2e_bread_user")
        page.fill("#email", "e2e_bread@example.com")
        page.fill("#password", "StrongPass123")
        page.click("#register-submit")
        page.wait_for_url("**/login")

        page.fill("#username", "e2e_bread_user")
        page.fill("#password", "StrongPass123")
        page.click("#login-submit")
        page.wait_for_url("**/dashboard")

        page.select_option("#calc-type", "divide")
        page.fill("#operand-a", "15")
        page.fill("#operand-b", "0")
        page.click("#add-calc-btn")
        page.wait_for_selector("#calc-alert:not(.hidden)")
        assert "Cannot divide by zero" in page.inner_text("#calc-alert")

        page.select_option("#calc-type", "add")
        page.fill("#operand-a", "25")
        page.fill("#operand-b", "17")
        page.click("#add-calc-btn")
        page.wait_for_selector("text=42")

        page.click("a:has-text('View')")
        page.wait_for_selector("#detail-result:has-text('42')")
        assert "add" in page.inner_text("#detail-type").lower()

        page.click("#edit-link")
        page.wait_for_selector("#edit-calc-form")
        page.select_option("#edit-type", "multiply")
        page.fill("#edit-operand-a", "6")
        page.fill("#edit-operand-b", "9")
        page.click("#save-edit-btn")
        page.wait_for_url("**/dashboard")
        page.wait_for_selector("text=54")

        page.click(".delete-calc-btn")
        page.wait_for_selector("#empty-state:not(.hidden)")

        browser.close()
