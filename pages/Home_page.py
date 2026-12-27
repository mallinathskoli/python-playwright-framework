from playwright.sync_api import Page

from locators import Cart_page_locators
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
        items = self.page.locator(Home_page_locators.MENU_ITEMS)
        items.first.wait_for()
        return items.count()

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

    def get_product_names(self):
        products = self.page.locator(Home_page_locators.PRODUCT_NAMES)
        products.wait_for()
        return products.all_inner_texts()

    def click_product(self,product_name):
        products = self.page.locator(Home_page_locators.PRODUCT_NAMES)
        products.get_by_text(product_name, exact=True).click()

    def add_to_cart(self, product_name):
        card = self.page.locator(Home_page_locators.PRODUCT_CARDS).filter(has=self.page.get_by_text(product_name, exact=True))
        card.get_by_role(
            Cart_page_locators.Cart_Locators.BUTTON_ROLE,
            name=Cart_page_locators.Cart_Locators.ADD_TO_CART_NAME,
        ).click()








