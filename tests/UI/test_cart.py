from playwright.sync_api import expect

from config.config import success_state
from locators import Cart_page_locators
from locators.Home_page_locators import Home_page_locators


def test_add_to_cart_page(home_page):
    products = ["Sauce Labs Backpack", "Sauce Labs Onesie"]

    for product_names in products:
        home_page.add_to_cart(product_names)

    badge_count = home_page.page.locator(Home_page_locators.CART_BADGE)
    expect(badge_count).to_have_text("2")

def test_remove_from_cart_page(home_page, cart_page):
    product_remove = "Sauce Labs Backpack"
    home_page.add_to_cart(product_remove)
    cart_page.open_cart()
    expect(cart_page.cart_item(product_remove)).to_be_visible()

    cart_page.remove_item(product_remove)
    expect(cart_page.cart_item(product_remove)).to_have_count(0)

def test_checkout_flow(home_page, cart_page):
    product_checkout = "Sauce Labs Backpack"

    home_page.add_to_cart(product_checkout)
    cart_page.open_cart()
    cart_page.checkout_item()
    expect(cart_page.page.locator(Cart_page_locators.Cart_Locators.SUCCESS_STATE)).to_have_text(success_state)





