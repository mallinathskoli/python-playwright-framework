from playwright.sync_api import Page
from config.config import last_name, first_name, postal_code
from locators import Cart_page_locators
from locators.Home_page_locators import Home_page_locators

C= Cart_page_locators.Cart_Locators
H = Home_page_locators

class CartPage:

    def __init__(self, page: Page):
        self.page = page
        self.rows = page.locator(C.CART_ITEMS)
        self.names = page.locator(H.PRODUCT_NAMES)
        self.checkout_button = page.locator(C.CHECKOUT)

    def open_cart(self):
        self.page.locator(H.CART_BADGE).click()

    def cart_item(self, product_name):
        return self.page.locator(C.CART_ITEMS).filter(
            has=self.page.get_by_text(product_name, exact=True)
        )

    def remove_item(self, product_name):
        self.cart_item(product_name).get_by_role(
            C.BUTTON_ROLE, name=C.REMOVE_NAME
        ).click()

    def checkout_item(self):
        self.page.locator(C.CHECKOUT).click()
        self.page.locator(C.FIRST_NAME).fill(first_name)
        self.page.locator(C.LAST_NAME).fill(last_name)
        self.page.locator(C.POSTAL_CODE).fill(postal_code)
        self.page.locator(C.CONTINUE).click()
        self.page.locator(C.FINISH).click()
        self.page.locator(C.GENERATE_PDF).click()

    def price_of(self, name):
        return self.cart_item(name).locator(H.PRODUCT_PRICES).inner_text()

    def remove(self, name):
            self.remove_item(name)

    def checkout(self):
            self.checkout_button.click()



