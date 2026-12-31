import re
import pytest
from playwright.sync_api import expect
from testdata.shop_data import PRODUCTS


@pytest.mark.parametrize("name", PRODUCTS)
@pytest.mark.ui
def test_detail_matches_listing(inventory, product_page, name):
    price = inventory.price_of(name)
    description = inventory.description_of(name)
    inventory.open_product(name)
    expect(product_page.back_button).to_be_visible()
    expect(product_page.name).to_have_text(name)
    expect(product_page.price).to_have_text(price)
    expect(product_page.description).to_have_text(description)


@pytest.mark.parametrize("name", PRODUCTS)
@pytest.mark.ui
def test_product_image(inventory, product_page, name):
    inventory.open_product(name)
    expect(product_page.image).to_be_visible()
    expect(product_page.image).to_have_attribute("alt", name)


@pytest.mark.parametrize("name", PRODUCTS)
@pytest.mark.ui
def test_back_to_inventory(inventory, product_page, page, name):
    inventory.open_product(name)
    product_page.back_button.click()
    expect(page).to_have_url(re.compile("inventory.html"))
    expect(inventory.items.first).to_be_visible()
