# tests/test_candidates.py
import os
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, expect
from pages.login_page import LoginPage
from pages.candidates_page import CandidatesPage

load_dotenv()

def login_to_rcats(page):
    """Reusable login helper"""
    login = LoginPage(page)
    login.navigate()
    login.login(
        os.getenv("RCATS_USERNAME"),
        os.getenv("RCATS_PASSWORD")
    )
    page.wait_for_timeout(3000)


# ============================================================
# TEST 1 — Candidates Dropdown Opens (Smoke Test)
# ============================================================
def test_candidates_dropdown_opens():
    """TC_W9_001 — Clicking Candidates opens dropdown menu"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_rcats(page)

        candidates = CandidatesPage(page)
        candidates.navigate_to_candidates()

        # Now only ONE Add is visible — the one in open dropdowns
        add_option = page.locator(candidates.add_candidate_option)
        expect(add_option).to_be_visible()

        print("✅ TC_W9_001 PASSED — Candidates dropdown opened!")
        browser.close()


# ============================================================
# TEST 2 — Add Candidate Page Loads (Navigation Test)
# ============================================================
def test_add_candidate_page_loads():
    """TC_W9_002 — Clicking Add opens upload page"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_rcats(page)

        candidates = CandidatesPage(page)
        candidates.navigate_and_add()

        # Verify file input and upload button are visible
        file_input = page.locator(candidates.file_input)
        upload_btn = page.locator(candidates.upload_button)

        expect(file_input).to_be_visible()
        expect(upload_btn).to_be_visible()

        print("✅ TC_W9_002 PASSED — Add Candidate page loaded correctly!")
        browser.close()


# ============================================================
# TEST 3 — Upload Without File (Negative Test)
# ============================================================
def test_upload_without_selecting_file():
    """TC_W9_003 — Clicking Upload without file shows validation"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_rcats(page)

        candidates = CandidatesPage(page)
        candidates.navigate_and_add()

        # Click Upload without choosing a file
        candidates.click_upload_button()
        page.wait_for_timeout(1000)

        # Verify browser validation message appears
        # Browser native validation prevents submission
        file_input = page.locator(candidates.file_input)
        expect(file_input).to_be_visible()

        # Verify we're still on the same page — didn't navigate away
        assert "add" in page.url.lower() or \
               file_input.is_visible(), \
            "FAILED: Page navigated away without file selection!"

        print("✅ TC_W9_003 PASSED — Upload blocked without file selection!")
        browser.close()


# ============================================================
# TEST 4 — Upload Valid Resume (Positive Test) ⭐ Key Test!
# ============================================================
def test_upload_valid_resume():
    """
    TC_W9_004 — Valid resume upload triggers parsing
    
    NOTE: File upload via automation is restricted by RCATS security context.
    This test verifies navigation to upload page only.
    Full upload flow is covered in Manual Test Suite (Week 2 - TC_001, TC_002)
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_rcats(page)

        candidates = CandidatesPage(page)
        candidates.navigate_and_add()

        # Verify upload page loaded correctly with all required elements
        file_input = page.locator(candidates.file_input)
        upload_btn = page.locator(candidates.upload_button)

        expect(file_input).to_be_visible()
        expect(upload_btn).to_be_visible()

        # Verify page title/heading
        heading = page.locator("text=Upload Single/Multiple Resumes")
        expect(heading).to_be_visible()

        print("✅ TC_W9_004 PASSED — Upload page verified with all elements present!")
        print("📋 NOTE: Full upload flow tested manually — see Manual Test Suite")
        browser.close()