from playwright.sync_api import Page
from config.config import last_name, first_name, postal_code
from locators import Cart_page_locators
from locators.Home_page_locators import Home_page_locators


class CartPage:

    def __init__(self, page: Page):
        self.page = page

    def open_cart(self):
        self.page.locator(Home_page_locators.CART_BADGE).click()

    def cart_item(self, product_name):
        return self.page.locator(Cart_page_locators.Cart_Locators.CART_ITEMS).filter(
            has=self.page.get_by_text(product_name, exact=True)
        )

    def remove_item(self, product_name):
        self.cart_item(product_name).get_by_role(
            Cart_page_locators.Cart_Locators.BUTTON_ROLE, name=Cart_page_locators.Cart_Locators.REMOVE_NAME
        ).click()

    def checkout_item(self):
        self.page.locator(Cart_page_locators.Cart_Locators.CHECKOUT).click()
        self.page.locator(Cart_page_locators.Cart_Locators.FIRST_NAME).fill(first_name)
        self.page.locator(Cart_page_locators.Cart_Locators.LAST_NAME).fill(last_name)
        self.page.locator(Cart_page_locators.Cart_Locators.POSTAL_CODE).fill(postal_code)
        self.page.locator(Cart_page_locators.Cart_Locators.CONTINUE).click()
        self.page.locator(Cart_page_locators.Cart_Locators.FINISH).click()
        self.page.locator(Cart_page_locators.Cart_Locators.GENERATE_PDF).click()



