from locators import common_locators, product_locators
from locators.common_locators import HeaderLocators, ItemLocators

E = common_locators.HeaderLocators
F = common_locators.ItemLocators
P = product_locators.ProductLocators


class ProductPage:
    def __init__(self, page):
        self.page = page
        self.name = page.locator(ItemLocators.NAME)
        self.description = page.locator(F.DESCRIPTION)
        self.price = page.locator(F.PRICE)
        self.image = page.locator(P.IMAGE)
        self.back_button = page.locator(P.BACK_BUTTON)
        self.add_button = page.get_by_role(F.BUTTON_ROLE, name=F.ADD_TO_CART_NAME)
        self.remove_button = page.get_by_role(F.BUTTON_ROLE, name=ItemLocators.REMOVE_NAME)
        self.cart_badge = page.locator(E.CART_BADGE)
