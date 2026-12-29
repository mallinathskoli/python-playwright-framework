from playwright.sync_api import expect

from locators import Cart_page_locators, Checkout_page_locators, Home_page_locators

C=Cart_page_locators.Cart_Locators
H =Checkout_page_locators.Checkout_Locators
D =Home_page_locators.Home_locators


class InventoryPage:

    def __init__(self, page):
        self.page = page
        self.items = page.locator(D.PRODUCT_CARDS)
        self.names = page.locator(D.PRODUCT_NAMES)
        self.prices = page.locator(D.PRODUCT_PRICES)
        self.sort_dropdown = page.locator(D.SORT_DROPDOWN)
        self.cart_badge = page.locator(D.CART_BADGE)
        self.cart_link = page.locator(D.SHOPPING_CART)
        self.product_images = page.locator(D.PRODUCT_IMAGE)
        self.page_title = self.page.locator(D.PAGE_TITLE)

    def card(self, name):
        return self.items.filter(has=self.page.get_by_text(name, exact=True))

    def add_button(self, name):
        return self.card(name).get_by_role(C.BUTTON_ROLE, name=C.ADD_TO_CART_NAME)

    def remove_button(self, name):
        return self.card(name).get_by_role(C.BUTTON_ROLE, name=C.REMOVE_NAME)

    def add(self, name):
        self.add_button(name).click()

    def remove(self, name):
        button = self.remove_button(name)

        expect(button).to_be_visible()
        button.click()

        expect(self.add_button(name)).to_be_visible()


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
        prices = []

        for p in self.prices.all_inner_texts():
            prices.append(float(p.replace("$", "")))

        return prices

    def open_cart(self):
        self.cart_link.click()


    def all_image_sources(self):
        print("Image count:", self.product_images.count())

        return [
            image.get_attribute("src")
            for image in self.product_images.all()
        ]


    def get_all_items(self):
        return self.items