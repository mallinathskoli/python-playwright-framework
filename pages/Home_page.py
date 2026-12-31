from playwright.sync_api import Page

from locators import checkout_locators, cart_locators, common_locators, menu_locators, inventory_locators
from locators.common_locators import HeaderLocators, ItemLocators
from locators.inventory_locators import InventoryLocators
from locators.menu_locators import MenuLocators

C = checkout_locators.Checkout_Locators
D = cart_locators.CartLocators
E = common_locators.HeaderLocators
F = common_locators.ItemLocators
M = menu_locators.MenuLocators
I = inventory_locators.InventoryLocators


class Homepage:

    def __init__(self, page: Page):
        self.page = page

    def get_homepage_title(self):
        return self.page.locator(E.TITLE)

    def open_menu(self):
        self.page.locator(M.OPEN_BUTTON).click()

    def get_menu_count(self):
        self.open_menu()
        items = self.page.locator(M.ITEMS)
        items.first.wait_for()
        return items.count()

    def close_menu(self):
        close_button = self.page.get_by_role(M.CLOSE_ROLE, name=MenuLocators.CLOSE_NAME)
        close_button.click()

    def expand_dynamic_catalog(self):
        self.open_menu()
        self.page.locator(M.DYNAMIC_CATALOG).click()

    def click_dynamic_submenu(self, submenu_locator):
        self.expand_dynamic_catalog()
        self.page.locator(submenu_locator).click()

    def get_dynamic_elements(self):
        self.expand_dynamic_catalog()
        return self.page.locator(M.SUBMENU_ITEMS).all_inner_texts()

    def log_out(self):
        self.open_menu()
        self.page.locator(M.LOGOUT).click()

    def about_us(self):
        self.open_menu()
        self.page.locator(M.ABOUT).click()

    def get_product_names(self):
        products = self.page.locator(F.NAME)
        products.wait_for()
        return products.all_inner_texts()

    def click_product(self, product_name):
        products = self.page.locator(F.NAME)
        products.get_by_text(product_name, exact=True).click()

    def add_to_cart(self, product_name):
        card = self.page.locator(I.CARD).filter(has=self.page.get_by_text(product_name, exact=True))
        card.get_by_role(
            F.BUTTON_ROLE,
            name=F.ADD_TO_CART_NAME,
        ).click()
