import re

import pytest
from playwright.sync_api import expect

from config.config import BACK_URL
from locators.login_locators import LoginLocators

@pytest.mark.ui
def assert_logged_out(page, inventory):
    expect(page.locator(LoginLocators.LOGIN_BUTTON)).to_be_visible()
    expect(inventory.items).to_have_count(0)

@pytest.mark.ui
def test_back_after_logout(page, inventory, menu):
    menu.logout()
    page.go_back()
    assert_logged_out(page, inventory)

@pytest.mark.ui
def test_direct_url_after_logout(page, inventory, menu):
    menu.logout()
    page.goto(BACK_URL)
    assert_logged_out(page, inventory)
    expect(page.locator(LoginLocators.ERROR)).to_have_text(
        re.compile("You can only access '/inventory.html' when you are logged in"))
