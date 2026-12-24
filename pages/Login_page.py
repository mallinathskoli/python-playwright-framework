from playwright.async_api import Page


class LoginPage():

    def __init__(self, page:Page):
        self.page = page

    def login(self, username_locator: str, username: str, password_locator: str, password: str, login_button):
        self.page.locator(username_locator).fill(username)
        self.page.locator(password_locator).fill(password)
        self.page.locator(login_button).click()











