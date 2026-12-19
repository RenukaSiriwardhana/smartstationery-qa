import os

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.login_input = "input[name='login']"
        self.password_input = "input[name='password']"

    def goto(self, url):
        self.page.goto(url, wait_until="domcontentloaded")

    def login(self, email, password):
        self.page.fill(self.login_input, email)
        self.page.fill(self.password_input, password)
        self.page.press(self.password_input, "Enter")

    def wait_for_login(self):
        self.page.wait_for_function(
            "() => !location.pathname.includes('/web/login')",
            timeout=15000,
        )