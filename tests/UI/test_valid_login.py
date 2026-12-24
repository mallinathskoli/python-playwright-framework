from pytest_playwright.pytest_playwright import page

from locators.Login_page_locators import Login_page_locators
from pages.Login_page import LoginPage
from testdata import login_data


def test_login(page, page_navigation):

    login_page = LoginPage(page)

    login_page.login(Login_page_locators.USERNAME_INPUT,
                    login_data.VALID_USER['username'],
                    Login_page_locators.PASSWORD_INPUT,
                    login_data.VALID_USER['password'],
                    Login_page_locators.LOGIN_BUTTON)

    assert page_navigation.get_title() == "Swag Labs"



