# tests/test_login.py
# This file describes WHAT to test
# It imports LoginPage and DashboardPage — doesn't care HOW they work!

import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, expect
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

load_dotenv()

# ============================================================
# TEST 1 — Valid Login (Positive Test)
# ============================================================
def test_valid_login():
    """TC_W8_001 — Valid credentials should land on dashboard"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Create page objects
        login = LoginPage(page)
        dashboard = DashboardPage(page)

        # Use page object methods — clean and readable!
        login.navigate()
        login.login(
            os.getenv("RCATS_USERNAME"),
            os.getenv("RCATS_PASSWORD")
        )

        # Verify we landed on dashboard
        page.wait_for_timeout(3000)
        assert dashboard.is_loaded(), "FAILED: Dashboard did not load after valid login!"

        print("✅ TC_W8_001 PASSED — Valid login successful!")
        browser.close()


# ============================================================
# TEST 2 — Invalid Password (Negative Test)
# ============================================================
def test_invalid_password():
    """TC_W8_002 — Wrong password should stay on login page"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)

        login.navigate()
        login.login(
            os.getenv("RCATS_USERNAME"),
            "WrongPassword123!"
        )

        # Verify we stayed on login page
        page.wait_for_timeout(2000)
        expect(page).to_have_url("https://rcats.novisync.com/")

        print("✅ TC_W8_002 PASSED — Invalid login correctly rejected!")
        browser.close()


# ============================================================
# TEST 3 — Empty Username (Negative Test)
# ============================================================
def test_empty_username():
    """TC_W8_003 — Empty username should not allow login"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)

        login.navigate()
        login.login("", os.getenv("RCATS_PASSWORD"))

        # Verify we stayed on login page
        page.wait_for_timeout(2000)
        expect(page).to_have_url("https://rcats.novisync.com/")

        print("✅ TC_W8_003 PASSED — Empty username correctly rejected!")
        browser.close()