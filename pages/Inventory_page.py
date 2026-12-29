from locators import Cart_page_locators, Checkout_page_locators, Home_page_locators

C=Cart_page_locators.Cart_Locators
H =Checkout_page_locators.Checkout_Locators
D =Home_page_locators.Home_locators


class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.items = page.locator('[data-test="inventory-item"]')
        self.names = page.locator('[data-test="inventory-item-name"]')
        self.prices = page.locator('[data-test="inventory-item-price"]')
        self.sort_dropdown = page.locator('[data-test="product-sort-container"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')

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
        return self.card(name).locator(H.ITEM_PRICES).inner_text()

    def description_of(self, name):
        return self.card(name).locator(H.ITEM_DESC).inner_text()

    def image_of(self, name):
        return self.card(name).locator(D.PRODUCT_IMAGE)

    def open_product(self, name):
        self.names.get_by_text(name, exact=True).click()

    def sort_by(self, value):
        self.sort_dropdown.select_option(value)

    def all_names(self):
        return self.names.all_inner_texts()

    def all_prices(self):
        return [float(p.replace("$", "")) for p in self.prices.all_inner_texts()]

    def open_cart(self):
        self.cart_link.click()