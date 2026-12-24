from locators.Login_page_locators import Login_page_locators
from testdata import login_data


def test_valid_login(base_page,login_page):

    base_page.navigate()
    login_page.login(Login_page_locators.USERNAME_INPUT,
                    login_data.VALID_USER["username"],
                    Login_page_locators.PASSWORD_INPUT,
                    login_data.VALID_USER["password"],
                    Login_page_locators.LOGIN_BUTTON)







