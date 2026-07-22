class LoginPage:

    def __init__(self, page):
        self.page = page
        self.username_field = "input[name='username']"
        self.password_field = "input[name='password']"
        self.login_button = "button:has-text('Login')"

    def navigate(self):
        self.page.goto("https://rcats.novisync.com/")

    def enter_username(self, username):
        self.page.fill(self.username_field, username)

    def enter_password(self, password):
        self.page.fill(self.password_field, password)

    def click_login(self):
        self.page.click(self.login_button)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def clear_fields(self):
        self.page.fill(self.username_field, "")
        self.page.fill(self.password_field, "")