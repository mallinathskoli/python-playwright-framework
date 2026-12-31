import pytest
from playwright.sync_api import expect


@pytest.mark.parametrize("option,reverse", [("az", False), ("za", True)])
@pytest.mark.ui
def test_sort_by_name(inventory, option, reverse):
    inventory.sort_by("za" if option == "az" else "az")
    inventory.sort_by(option)
    expect(inventory.sort_dropdown).to_have_value(option)
    names = inventory.all_names()
    assert names == sorted(names, reverse=reverse)


@pytest.mark.parametrize("option,reverse", [("lohi", False), ("hilo", True)])
@pytest.mark.ui
def test_sort_by_price(inventory, option, reverse):
    inventory.sort_by(option)
    expect(inventory.sort_dropdown).to_have_value(option)
    prices = inventory.all_prices()
    assert prices == sorted(prices, reverse=reverse)
