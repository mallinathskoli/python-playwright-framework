class Menu_list:
    def __init__(self, page):
        self.open_button = page.get_by_role("button", name="Open Menu")
        self.close_button = page.get_by_role("button", name="Close Menu")
        self.logout_link = page.locator('[data-test="logout-sidebar-link"]')
        self.reset_link = page.locator('[data-test="reset-sidebar-link"]')

    def logout(self):
        self.open_button.click()
        self.logout_link.click()

    def reset_app_state(self):
        self.open_button.click()
        self.reset_link.click()