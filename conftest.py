import pytest

from locators.Login_page_locators import Login_page_locators
from pages.Base_page import BasePage
from pages.Cart_page import CartPage
from pages.Home_page import Homepage
from pages.Login_page import LoginPage
from testdata import login_data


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
    logged_in.login(Login_page_locators.USERNAME_INPUT,
                    login_data.VALID_USER["username"],
                    Login_page_locators.PASSWORD_INPUT,
                    login_data.VALID_USER["password"],
                    Login_page_locators.LOGIN_BUTTON)
    return logged_in


@pytest.fixture()
def home_page(page, logged_in_page):
    return Homepage(page)

@pytest.fixture()
def cart_page(page, home_page):
    return CartPage(page)


