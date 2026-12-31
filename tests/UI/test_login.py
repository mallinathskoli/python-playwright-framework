import pytest
from playwright.sync_api import expect

from config.config import LOGGED_IN_TITLE
from testdata import login_data
from locators.common_locators import HeaderLocators
from locators.login_locators import LoginLocators

@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login(base_page, login_page):
    base_page.navigate()
    login_page.login(LoginLocators.USERNAME,
                     login_data.VALID_USER["username"],
                     LoginLocators.PASSWORD,
                     login_data.VALID_USER["password"],
                     LoginLocators.LOGIN_BUTTON)
    expect(
        login_page.page.locator(HeaderLocators.TITLE)
    ).to_have_text(LOGGED_IN_TITLE)


@pytest.mark.parametrize(
    "username, password, error_message",
    login_data.INVALID_USER,
)
@pytest.mark.ui
@pytest.mark.smoke
def test_invalid_login(base_page, login_page, username, password, error_message):
    base_page.navigate()
    login_page.login(LoginLocators.USERNAME,
                     username,
                     LoginLocators.PASSWORD,
                     password,
                     LoginLocators.LOGIN_BUTTON
                     )
    error = login_page.page.locator(LoginLocators.ERROR)
    expect(error).to_contain_text(error_message)
