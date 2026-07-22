# pages/dashboard_page.py
# This file describes HOW to interact with the RCATS dashboard
# After login — what can we verify on the dashboard?

class DashboardPage:

    def __init__(self, page):
        self.page = page
        
        # Dashboard elements to verify
        self.dashboard_heading = "text=Dashboard"
        self.nav_menu = ".navbar"  # adjust based on actual RCATS HTML

    def is_loaded(self):
        """Check if dashboard has loaded successfully"""
        return self.page.url != "https://rcats.novisync.com/"

    def get_current_url(self):
        """Return current URL"""
        return self.page.url