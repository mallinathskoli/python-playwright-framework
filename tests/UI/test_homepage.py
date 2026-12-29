import re

import pytest
from playwright.sync_api import expect
from config.config import about_url, back_url
from locators import Login_page_locators, Home_page_locators
from testdata.home_page_data import SUBMENU_OPTIONS, SUBMENU_NAMES
from testdata.shop_data import BACKPACK, ONESIE


def test_home_page_title(home_page):
    heading = home_page.get_homepage_title().text_content()
    assert heading == "Products"

def test_menu_open_close(home_page):
    home_page.open_menu()
    expect(home_page.page.locator(Home_page_locators.Home_locators.ALL_ITEMS)).to_be_visible()
    home_page.close_menu()
    role, name = Home_page_locators.Home_locators.MENU_ITEMS_CLOSE
    expect(home_page.page.get_by_role(role, name=name)).to_be_hidden()

def test_home_page_menu(home_page):
    item_count = home_page.get_menu_count()
    assert item_count == 5
    home_page.close_menu()

def test_dynamic_catalog_expanding(home_page):
    home_page.expand_dynamic_catalog()
    expect(home_page.page.locator(Home_page_locators.Home_locators.LAZY_LOAD)).to_be_visible()
    home_page.page.locator(Home_page_locators.Home_locators.DYNAMIC_CATALOG).click()
    expect(home_page.page.locator(Home_page_locators.Home_locators.LAZY_LOAD)).to_be_hidden()

def test_logout(home_page):
    home_page.log_out()
    expect(home_page.page.locator(Login_page_locators.Login_page_locators.LOGIN_BUTTON)).to_be_visible()

@pytest.mark.parametrize(
    "submenu_locator, expected_title",
    SUBMENU_OPTIONS,
    ids=["lazy_load", "spinner", "slider"],
)
def test_dynamic_submenu_redirection(home_page, submenu_locator, expected_title):
    home_page.click_dynamic_submenu(submenu_locator)
    title = home_page.page.locator(Home_page_locators.Home_locators.HOMEPAGE_TITLE)
    expect(title).to_have_text(expected_title)

def test_dynamic_submenu_items(home_page):
    actual_items = home_page.get_dynamic_elements()
    assert actual_items == SUBMENU_NAMES

def test_log_out(home_page):
    home_page.log_out()

def test_about_us_page(home_page):
    home_page.about_us()
    expect(home_page.page).to_have_url(about_url)
    home_page.page.go_back()
    expect(home_page.page).to_have_url(back_url)

@pytest.mark.parametrize("product_name", [BACKPACK, ONESIE])
def test_open_product(home_page, product_name):
    home_page.click_product(product_name)
    title = home_page.page.locator(Home_page_locators.Home_locators.PRODUCT_NAMES)
    expect(title).to_have_count(1)
    expect(title).to_have_text(product_name)

















