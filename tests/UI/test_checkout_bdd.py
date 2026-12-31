from playwright.sync_api import expect
from pytest_bdd import scenarios, given, when, then, parsers

scenarios("features/checkout.feature")

@given("I am logged in as a standard user")
def logged_in(inventory):
    pass  # the inventory fixture handles login


@when(parsers.parse('I add "{product}" to the cart'))
def add_product(inventory, product):
    inventory.add(product)


@when(parsers.parse('I check out as "{first}" "{last}" "{zip_code}"'))
def check_out(inventory, cart_page, checkout, first, last, zip_code):
    inventory.open_cart()
    cart_page.checkout()
    checkout.submit_info(first, last, zip_code)
    checkout.finish_button.click()


@then(parsers.parse('I see the message "{message}"'))
def see_message(checkout, message):
    expect(checkout.complete_header).to_have_text(message)