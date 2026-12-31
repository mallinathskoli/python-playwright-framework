import pytest
from playwright.sync_api import expect

from config.config import ABOUT_URL, BACK_URL
from testdata.home_page_data import SUBMENU_OPTIONS, SUBMENU_NAMES
from testdata.shop_data import BACKPACK, ONESIE
from locators.common_locators import HeaderLocators, ItemLocators
from locators.login_locators import LoginLocators
from locators.menu_locators import MenuLocators

@pytest.mark.ui
@pytest.mark.smoke
def test_home_page_title(home_page):
    heading = home_page.get_homepage_title().text_content()
    assert heading == "Products"

@pytest.mark.ui
def test_menu_open_close(home_page):
    home_page.open_menu()
    expect(home_page.page.locator(MenuLocators.ALL_ITEMS)).to_be_visible()
    home_page.close_menu()
    close_button = home_page.page.get_by_role(MenuLocators.CLOSE_ROLE, name=MenuLocators.CLOSE_NAME)
    expect(close_button).to_be_hidden()

@pytest.mark.ui
def test_home_page_menu(home_page):
    item_count = home_page.get_menu_count()
    assert item_count == 5
    home_page.close_menu()

@pytest.mark.ui
def test_dynamic_catalog_expanding(home_page):
    home_page.expand_dynamic_catalog()
    expect(home_page.page.locator(MenuLocators.LAZY_LOAD)).to_be_visible()
    home_page.page.locator(MenuLocators.DYNAMIC_CATALOG).click()
    expect(home_page.page.locator(MenuLocators.LAZY_LOAD)).to_be_hidden()

@pytest.mark.ui
@pytest.mark.smoke
def test_logout(home_page):
    home_page.log_out()
    expect(home_page.page.locator(LoginLocators.LOGIN_BUTTON)).to_be_visible()


@pytest.mark.parametrize(
    "submenu_locator, expected_title",
    SUBMENU_OPTIONS,
    ids=["lazy_load", "spinner", "slider"],
)
@pytest.mark.ui
def test_dynamic_submenu_redirection(home_page, submenu_locator, expected_title):
    home_page.click_dynamic_submenu(submenu_locator)
    title = home_page.page.locator(HeaderLocators.TITLE)
    expect(title).to_have_text(expected_title)

@pytest.mark.ui
def test_dynamic_submenu_items(home_page):
    actual_items = home_page.get_dynamic_elements()
    assert actual_items == SUBMENU_NAMES

@pytest.mark.ui
def test_about_us_page(home_page):
    home_page.about_us()
    expect(home_page.page).to_have_url(ABOUT_URL)
    home_page.page.go_back()
    expect(home_page.page).to_have_url(BACK_URL)


@pytest.mark.parametrize("product_name", [BACKPACK, ONESIE])
@pytest.mark.ui
def test_open_product(home_page, product_name):
    home_page.click_product(product_name)
    title = home_page.page.locator(ItemLocators.NAME)
    expect(title).to_have_count(1)
    expect(title).to_have_text(product_name)
