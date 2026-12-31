import pytest
from playwright.sync_api import expect

from config.config import SUCC_STATE
from locators import checkout_locators
from testdata.shop_data import BACKPACK, ONESIE
from locators.common_locators import HeaderLocators

@pytest.mark.ui
def test_cart_badge_count(home_page):
    products = [BACKPACK, ONESIE]
    for product_names in products:
        home_page.add_to_cart(product_names)

    badge_count = home_page.page.locator(HeaderLocators.CART_BADGE)
    expect(badge_count).to_have_text("2")

@pytest.mark.ui
def test_cart_item_name_and_price(inventory, cart_page):
    price = inventory.price_of(BACKPACK)
    inventory.add(BACKPACK)
    expect(inventory.cart_badge).to_have_text("1")
    cart_page.open_cart()
    expect(cart_page.names).to_have_text([BACKPACK])
    assert cart_page.price_of(BACKPACK) == price

@pytest.mark.ui
@pytest.mark.smoke
def test_checkout_flow(home_page, cart_page):
    product_checkout = "Sauce Labs Backpack"
    home_page.add_to_cart(product_checkout)
    cart_page.open_cart()
    cart_page.checkout_item()
    expect(cart_page.page.locator(checkout_locators.Checkout_Locators.SUCCESS_STATE)).to_have_text(SUCC_STATE)

@pytest.mark.ui
def test_remove_items_from_cart_updates_list_and_badge(home_page, cart_page):
    backpack = "Sauce Labs Backpack"
    bike_light = "Sauce Labs Bike Light"
    badge = home_page.page.locator(HeaderLocators.CART_BADGE)

    home_page.add_to_cart(backpack)
    home_page.add_to_cart(bike_light)

    cart_page.open_cart()
    expect(cart_page.cart_item(backpack)).to_be_visible()
    expect(cart_page.cart_item(bike_light)).to_be_visible()

    cart_page.remove_item(backpack)
    expect(cart_page.cart_item(backpack)).to_have_count(0)
    expect(cart_page.cart_item(bike_light)).to_be_visible()
    expect(badge).to_have_text("1")

    cart_page.remove_item(bike_light)
    expect(cart_page.cart_item(bike_light)).to_have_count(0)
    expect(badge).to_have_count(0)

@pytest.mark.ui
def test_remove_from_products_page_restores_add_button(inventory):
    inventory.add(BACKPACK)
    inventory.remove(BACKPACK)
    expect(inventory.add_button(BACKPACK)).to_be_visible()
    expect(inventory.cart_badge).to_have_count(0)

@pytest.mark.ui
def test_reset_app_state_empties_cart(inventory, menu):
    inventory.add(BACKPACK)
    menu.reset_app_state()
    expect(inventory.cart_badge).to_have_count(0)

@pytest.mark.xfail(reason="Known bug: button stays 'Remove' after reset", strict=True)
@pytest.mark.ui
def test_reset_app_state_resets_buttons(inventory, menu):
    inventory.add(BACKPACK)
    menu.reset_app_state()
    expect(inventory.cart_badge).to_have_count(0)
    expect(inventory.add_button(BACKPACK)).to_be_visible()
