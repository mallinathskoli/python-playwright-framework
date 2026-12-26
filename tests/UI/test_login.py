import pytest
from playwright.sync_api import expect

from config.config import after_login_title
from locators.Home_page_locators import Home_page_locators
from locators.Login_page_locators import Login_page_locators
from testdata import login_data

def test_valid_login(base_page,logged_in_page):
    base_page.navigate()
    logged_in_page.login(Login_page_locators.USERNAME_INPUT,
                    login_data.VALID_USER["username"],
                    Login_page_locators.PASSWORD_INPUT,
                    login_data.VALID_USER["password"],
                    Login_page_locators.LOGIN_BUTTON)
    title = logged_in_page.page.locator(Home_page_locators.HOMEPAGE_TITLE)
    expect(title).to_have_text(after_login_title)

@pytest.mark.parametrize(
    "username, password, error_message",
    login_data.INVALID_USER,
)

def test_invalid_login(base_page, login_page, username, password, error_message):
    base_page.navigate()
    login_page.login(Login_page_locators.USERNAME_INPUT,
                     username,
                     Login_page_locators.PASSWORD_INPUT,
                     password,
                     Login_page_locators.LOGIN_BUTTON
                     )
    error = login_page.page.locator(Login_page_locators.ERROR_MESSAGE)
    expect(error).to_contain_text(error_message)









