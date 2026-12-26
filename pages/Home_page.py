from playwright.sync_api import Page

from locators.Home_page_locators import Home_page_locators


class Homepage:

    def __init__(self, page:Page):
        self.page = page

    def get_homepage_title(self):
        return self.page.locator(Home_page_locators.HOMEPAGE_TITLE).text_content()

    def open_menu(self):
        self.page.locator(Home_page_locators.HOMEPAGE_MENU).click()

    def get_menu_count(self):
        self.open_menu()
        return self.page.locator(Home_page_locators.MENU_ITEMS).count()

    def close_menu(self):
        role, name = Home_page_locators.MENU_ITEMS_CLOSE
        close_button = self.page.get_by_role(role, name =name)
        close_button.click()

    def expand_dynamic_catalog(self):
        self.open_menu()
        self.page.locator(Home_page_locators.DYNAMIC_CATALOG).click()

    def click_dynamic_submenu(self, submenu_locator):
        self.expand_dynamic_catalog()
        self.page.locator(submenu_locator).click()

    def get_dynamic_elements(self):
        self.expand_dynamic_catalog()
        return self.page.locator(Home_page_locators.DYNAMIC_SUBMENU_ITEMS).all_inner_texts()

    def log_out(self):
        self.open_menu()
        self.page.locator(Home_page_locators.LOGOUT).click()


    def about_us(self):
        self.open_menu()
        self.page.locator(Home_page_locators.ABOUT).click()





