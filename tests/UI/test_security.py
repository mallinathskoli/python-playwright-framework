import re
from playwright.sync_api import expect
from config.config import back_url
from locators.login_locators import LoginLocators

def assert_logged_out(page, inventory):
    expect(page.locator(LoginLocators.LOGIN_BUTTON)).to_be_visible()
    expect(inventory.items).to_have_count(0)


def test_back_after_logout(page, inventory, menu):
    menu.logout()
    page.go_back()
    assert_logged_out(page, inventory)


def test_direct_url_after_logout(page, inventory, menu, BACK_URL=None):
    menu.logout()
    page.goto(back_url)
    assert_logged_out(page, inventory)
    expect(page.locator(LoginLocators.ERROR)).to_have_text(
        re.compile("You can only access '/inventory.html' when you are logged in"))
