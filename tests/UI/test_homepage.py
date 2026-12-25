from playwright.sync_api import expect

from locators.Home_page_locators import Home_page_locators

def test_home_page_title(home_page):
    heading = home_page.get_homepage_title()
    assert heading == "Products"

def test_menu_open_close(home_page):
    home_page.open_menu()
    expect(home_page.page.locator(Home_page_locators.ALL_ITEMS)).to_be_visible()
    home_page.close_menu()
    role, name = Home_page_locators.MENU_ITEMS_CLOSE
    expect(home_page.page.get_by_role(role, name=name)).to_be_hidden()

def test_home_page_menu(home_page):
    item_count = home_page.get_menu_count()
    assert item_count == 5
    home_page.close_menu()

def test_dynamic_catalog_expanding(home_page):
    home_page.expand_dynamic_catalog()
    expect(home_page.page.locator(Home_page_locators.LAZY_LOAD)).to_be_visible()
    home_page.page.locator(Home_page_locators.DYNAMIC_CATALOG).click()
    expect(home_page.page.locator(Home_page_locators.LAZY_LOAD)).to_be_hidden()
























