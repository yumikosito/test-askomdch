from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.account_link = page.get_by_role("link", name="Account", exact=True)
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.reg_username_input = page.locator("#reg_username")
        self.reg_email_input = page.locator("#reg_email")
        self.reg_password_input = page.locator("#reg_password")
        
        self.login_button = page.get_by_role("button", name="Log in")
        self.register_button = page.get_by_role("button", name="Register")
        self.logout_link = page.get_by_role("link", name="Log out")
        
        
    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        
    def register(self, username: str, email: str, password: str):
        self.reg_username_input.fill(username)
        self.reg_email_input.fill(email)
        self.reg_password_input.fill(password)
        self.register_button.click()

    def reset_password(self, username: str):
        self.page.get_by_text("Lost your password?").click()
        self.page.get_by_label("Username or email").fill(username)
        self.page.get_by_role("button", name="Reset password").click()