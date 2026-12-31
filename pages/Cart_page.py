from playwright.sync_api import Page
from config.config import last_name, first_name, postal_code
from locators import checkout_locators, cart_locators, common_locators
from locators.cart_locators import CartLocators
from locators.common_locators import HeaderLocators, ItemLocators

C=checkout_locators.Checkout_Locators
D=cart_locators.CartLocators
E=common_locators.HeaderLocators
F=common_locators.ItemLocators

class CartPage:

    def __init__(self, page: Page):
        self.page = page
        self.rows = page.locator(CartLocators.ROW)
        self.names = page.locator(ItemLocators.NAME)
        self.checkout_button = page.locator(D.CHECKOUT_BUTTON)

    def open_cart(self):
        self.page.locator(E.CART_BADGE).click()

    def cart_item(self, product_name):
        return self.page.locator(D.ROW).filter(
            has=self.page.get_by_text(product_name, exact=True)
        )

    def remove_item(self, product_name):
        self.cart_item(product_name).get_by_role(
            ItemLocators.BUTTON_ROLE, name=F.REMOVE_NAME
        ).click()

    def checkout_item(self):
        self.page.locator(CartLocators.CHECKOUT_BUTTON).click()
        self.page.locator(C.FIRST_NAME).fill(first_name)
        self.page.locator(C.LAST_NAME).fill(last_name)
        self.page.locator(C.POSTAL_CODE).fill(postal_code)
        self.page.locator(C.CONTINUE).click()
        self.page.locator(C.FINISH).click()
        self.page.locator(C.GENERATE_PDF).click()

    def price_of(self, name):
        return self.cart_item(name).locator(F.PRICE).inner_text()

    def remove(self, name):
            self.remove_item(name)

    def checkout(self):
            self.checkout_button.click()
