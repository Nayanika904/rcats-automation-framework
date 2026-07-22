# pages/candidates_page.py
import os

class CandidatesPage:

    def __init__(self, page):
        self.page = page

        self.candidates_menu = "button:has-text('Candidates')"
        
        # Change THIS line:
        self.add_candidate_option = "div.dropdown.show label.dropdown-item:has-text('Add')"
        
        self.file_input = "#resumeFile"
        self.upload_button = "button[type='submit']:has-text('Upload Resumes')"
        self.duplicate_message = "text=duplicate"
        self.test_resume = os.path.join(
            os.path.dirname(__file__),
            "..", "test_data", "test_resume.pdf"
        )
    def navigate_to_candidates(self):
        """Click Candidates dropdown and wait for it to open"""
        self.page.click(self.candidates_menu)
        # Wait for the parent div to get 'show' class
        self.page.wait_for_timeout(500)

    def click_add_candidate(self):
        """Click Add inside the currently OPEN dropdown only"""
        # Find the parent div that has 'show' class (the open dropdown)
        # Then find Add label inside THAT open dropdown only
        self.page.locator(
            "div.dropdown.show label.dropdown-item:has-text('Add')"
        ).click()
        self.page.wait_for_timeout(2000)

    def navigate_and_add(self):
        """Open Candidates dropdown then click Add"""
        self.navigate_to_candidates()
        self.click_add_candidate()

    def upload_resume(self, file_path=None):
        """Upload a resume file"""
        resume = file_path or self.test_resume
        self.page.set_input_files(self.file_input, resume)

    def click_upload_button(self):
        """Click Upload Resumes button"""
        self.page.click(self.upload_button)
        self.page.wait_for_timeout(3000)

    def is_duplicate_message_shown(self):
        """Check if duplicate candidate message appears"""
        return self.page.locator(self.duplicate_message).is_visible()

    def are_candidate_fields_populated(self):
        """Check if parsing worked"""
        name_field = self.page.locator("input[name='name']")
        if name_field.count() > 0:
            return name_field.input_value() != ""
        return False