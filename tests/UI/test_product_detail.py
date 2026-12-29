import pytest
from playwright.sync_api import expect

from testdata.shop_data import PRODUCTS


@pytest.mark.parametrize("name", PRODUCTS)
def test_detail_matches_listing(inventory, product_page, name):
    price = inventory.price_of(name)
    description = inventory.description_of(name)
    inventory.open_product(name)
    expect(product_page.back_button).to_be_visible()
    expect(product_page.name).to_have_text(name)
    expect(product_page.price).to_have_text(price)
    expect(product_page.description).to_have_text(description)