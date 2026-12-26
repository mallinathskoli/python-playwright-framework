from playwright.sync_api import Page
from config.config import last_name, first_name, postal_code
from locators import Cart_page_locators

class CartPage:

    def __init__(self, page: Page):
        self.page = page

    def open_cart(self):
        self.page.locator(Cart_page_locators.CART_LINK).click()

    def cart_item(self, product_name):
        return self.page.locator(Cart_page_locators.CART_ITEMS).filter(
            has=self.page.get_by_text(product_name, exact=True)
        )

    def remove_item(self, product_name):
        self.cart_item(product_name).get_by_role(
            Cart_page_locators.BUTTON_ROLE, name=Cart_page_locators.REMOVE_NAME
        ).click()

    def checkout_item(self):
        self.page.locator(Cart_page_locators.CHECKOUT).click()
        self.page.locator(Cart_page_locators.FIRST_NAME).fill(first_name)
        self.page.locator(Cart_page_locators.LAST_NAME).fill(last_name)
        self.page.locator(Cart_page_locators.POSTAL_CODE).fill(postal_code)
        self.page.locator(Cart_page_locators.CONTINUE).click()
        self.page.locator(Cart_page_locators.FINISH).click()
        self.page.locator(Cart_page_locators.GENERATE_PDF).click()



