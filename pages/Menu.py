from locators import menu_locators

M=menu_locators.MenuLocators

class Menu_list:

    def __init__(self, page):
            self.open_button = page.locator(M.OPEN_BUTTON)
            self.close_button = page.get_by_role(M.CLOSE_ROLE, name=M.CLOSE_NAME)
            self.logout_link = page.locator(M.LOGOUT)
            self.reset_link = page.locator(M.RESET_APP_STATE)

    def logout(self):
            self.open_button.click()
            self.logout_link.click()

    def reset_app_state(self):
            self.open_button.click()
            self.reset_link.click()
