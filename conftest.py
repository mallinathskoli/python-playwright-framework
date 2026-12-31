import os

import pytest
from playwright.sync_api import sync_playwright

from pages import Login_page
from pages.Base_page import BasePage
from pages.Cart_page import CartPage
from pages.Checkout_page import CheckoutPage
from pages.Home_page import Homepage
from pages.Inventory_page import InventoryPage
from pages.Login_page import LoginPage
from pages.Menu import Menu_list
from pages.Product_page import ProductPage
from testdata import login_data
from locators.login_locators import LoginLocators


@pytest.fixture
def page():
    browser_name = os.getenv("BROWSER", "chromium")

    with sync_playwright() as p:
        browser_type = getattr(p, browser_name)

        browser = browser_type.launch(headless=True)

        context = browser.new_context()
        page = context.new_page()

        yield page

        browser.close()


@pytest.fixture()
def base_page(page):
    return BasePage(page)


@pytest.fixture()
def login_page(page):
    # only creates the page object, no login
    return LoginPage(page)


@pytest.fixture()
def logged_in_page(page, base_page):
    base_page.navigate()
    logged_in = LoginPage(page)
    logged_in.login(LoginLocators.USERNAME,
                    login_data.VALID_USER["username"],
                    LoginLocators.PASSWORD,
                    login_data.VALID_USER["password"],
                    LoginLocators.LOGIN_BUTTON)
    return logged_in


@pytest.fixture()
def home_page(page, logged_in_page):
    return Homepage(page)


@pytest.fixture()
def cart_page(page, home_page):
    return CartPage(page)


@pytest.fixture()
def inventory(logged_in_page, page):
    return InventoryPage(page)


@pytest.fixture()
def checkout(home_page, page):
    return CheckoutPage(page)


@pytest.fixture()
def menu(page, home_page):
    return Menu_list(page)


@pytest.fixture()
def product_page(page, home_page):
    return ProductPage(page)


@pytest.fixture
def problem_user_page(page):
    base_page = BasePage(page)
    login_page = LoginPage(page)

    base_page.navigate()

    login_page.login(
        Login_page.LoginLocators.USERNAME,
        login_data.PROBLEM_USER["username"],
        Login_page.LoginLocators.PASSWORD,
        login_data.PROBLEM_USER["password"],
        Login_page.LoginLocators.LOGIN_BUTTON
    )

    return page
