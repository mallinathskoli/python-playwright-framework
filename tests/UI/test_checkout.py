import pytest
from playwright.sync_api import expect
from conftest import inventory
from testdata.shop_data import CHECKOUT_ERRORS, BACKPACK, CUSTOMER, BIKE_LIGHT, ONESIE

@pytest.mark.ui
@pytest.mark.smoke
def go_to_checkout(inventory, cart_page, *names):
    for name in names:
        inventory.add(name)
    cart_page.open_cart()
    cart_page.checkout()

@pytest.mark.parametrize(
    "first,last,zip_code,message",
    CHECKOUT_ERRORS,
    ids=["no_first_name", "no_last_name", "no_postal_code"]
)
@pytest.mark.ui
@pytest.mark.smoke
def test_checkout_required_fields(inventory, cart_page, checkout, first, last, zip_code, message):
    go_to_checkout(inventory, cart_page, BACKPACK)
    checkout.submit_info(first, last, zip_code)
    expect(checkout.error).to_have_text(message)

@pytest.mark.ui
@pytest.mark.smoke
def test_checkout_totals(inventory, cart_page, checkout):
    go_to_checkout(inventory, cart_page, BACKPACK, BIKE_LIGHT, ONESIE)
    checkout.submit_info(CUSTOMER["first"], CUSTOMER["last"], CUSTOMER["zip"])
    expect(checkout.prices).to_have_count(3)

    item_total = checkout.get_item_total()
    assert item_total == pytest.approx(checkout.sum_of_item_prices())
    assert checkout.get_total() == pytest.approx(item_total + checkout.get_tax())

@pytest.mark.ui
@pytest.mark.smoke
def test_complete_order(inventory, cart_page, checkout):
    go_to_checkout(inventory, cart_page, BACKPACK)
    checkout.submit_info(CUSTOMER["first"], CUSTOMER["last"], CUSTOMER["zip"])
    checkout.finish_button.click()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")
    expect(inventory.cart_badge).to_have_count(0)
