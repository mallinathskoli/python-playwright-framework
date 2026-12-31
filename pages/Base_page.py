from playwright.sync_api import Page

from config.config import BASE_URL


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def navigate(self):
        self.page.goto(BASE_URL)

    def get_title(self):
        return self.page.title()

    def get_url(self):
        return self.page.url

    def get_homepage(self):
        return self.page.title()
