from locators.Home_page_locators import Home_page_locators
from locators import Cart_page_locators

L = Home_page_locators
C = Cart_page_locators.Cart_Locators


class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.items = page.locator(L.PRODUCT_CARDS)
        self.names = page.locator(L.PRODUCT_NAMES)
        self.prices = page.locator(L.PRODUCT_PRICES)
        self.sort_dropdown = page.locator(L.SORT_DROPDOWN)
        self.cart_badge = page.locator(L.CART_BADGE)
        self.cart_link = page.locator(L.SHOPPING_CART)

    def card(self, name):
        return self.items.filter(has=self.page.get_by_text(name, exact=True))

    def add_button(self, name):
        return self.card(name).get_by_role(C.BUTTON_ROLE, name=C.ADD_TO_CART_NAME)

    def remove_button(self, name):
        return self.card(name).get_by_role(C.BUTTON_ROLE, name=C.REMOVE_NAME)

    def add(self, name):
        self.add_button(name).click()

    def remove(self, name):
        self.remove_button(name).click()

    def price_of(self, name):
        return self.card(name).locator(L.PRODUCT_PRICES).inner_text()

    def description_of(self, name):
        return self.card(name).locator(L.PRODUCT_DESCRIPTION).inner_text()

    def image_of(self, name):
        return self.card(name).locator(L.PRODUCT_IMAGE)

    def open_product(self, name):
        self.names.get_by_text(name, exact=True).click()

    def sort_by(self, value):
        self.sort_dropdown.select_option(value)

    def all_names(self):
        return self.names.all_inner_texts()

    def all_prices(self):
        return [float(p.replace("$", "")) for p in self.prices.all_inner_texts()]

