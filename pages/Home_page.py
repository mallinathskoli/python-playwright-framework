from playwright.sync_api import Page

from locators.Home_page_locators import Home_page_locators


class Homepage:

    def __init__(self, page:Page):
        self.page = page

    def get_homepage_title(self):
        return self.page.locator(Home_page_locators.Homepage_title).text_content()






