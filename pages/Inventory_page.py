from playwright.sync_api import expect

from locators import inventory_locators, menu_locators, common_locators, cart_locators, checkout_locators
from locators.common_locators import HeaderLocators, ItemLocators
from locators.inventory_locators import InventoryLocators

C = checkout_locators.Checkout_Locators
D = cart_locators.CartLocators
E = common_locators.HeaderLocators
F = common_locators.ItemLocators
M = menu_locators.MenuLocators
I = inventory_locators.InventoryLocators


class InventoryPage:

    def __init__(self, page):
        self.page = page
        self.items = page.locator(I.CARD)
        self.names = page.locator(F.DETAIL_NAME)
        self.prices = page.locator(F.PRICE)
        self.sort_dropdown = page.locator(I.SORT_DROPDOWN)
        self.cart_badge = page.locator(E.CART_BADGE)
        self.cart_link = page.locator(E.CART_LINK)
        self.product_images = page.locator(I.CARD_IMAGE)
        self.page_title = self.page.locator(E.TITLE)

    def card(self, name):
        return self.items.filter(has=self.page.get_by_text(name, exact=True))

    def add_button(self, name):
        return self.card(name).get_by_role(F.BUTTON_ROLE, name=ItemLocators.ADD_TO_CART_NAME)

    def remove_button(self, name):
        return self.card(name).get_by_role(F.BUTTON_ROLE, name=ItemLocators.REMOVE_NAME)

    def add(self, name):
        self.add_button(name).click()

    def remove(self, name):
        button = self.remove_button(name)

        expect(button).to_be_visible()
        button.click()

        expect(self.add_button(name)).to_be_visible()

    def price_of(self, name):
        return self.card(name).locator(F.PRICE).inner_text()

    def description_of(self, name):
        return self.card(name).locator(F.DESCRIPTION).inner_text()

    def image_of(self, name):
        return self.card(name).locator(I.CARD_IMAGE)

    def open_product(self, name):
        card = self.card(name)
        link = card.locator("[data-test$='title-link']")

        print("Product:", name)
        print("Card count:", card.count())
        print("Title link count:", link.count())
        print("Title link visible:", link.is_visible() if link.count() == 1 else "Not unique")

        link.click()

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
