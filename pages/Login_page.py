from playwright.sync_api import Page
from locators.inventory_locators import InventoryLocators
from locators.login_locators import LoginLocators


class LoginPage:

    def __init__(self, page:Page):
        self.product_images = None
        self.page = page
        self.product_images = page.locator(InventoryLocators.CARD_IMAGE)


    def login(self, username_locator: str, username: str, password_locator: str, password: str, login_button):
        self.page.locator(username_locator).fill(username)
        self.page.locator(password_locator).fill(password)
        self.page.locator(login_button).click()
        print("URL after click:", self.page.url)

        print("Login button visible:",
              self.page.locator(login_button).is_visible())

        print("Error message:",
              self.page.locator(LoginLocators.ERROR).all_inner_texts())


    def all_image_sources(self):
        return self.product_images.evaluate_all(
            "(images) => images.map(img => img.getAttribute('src'))"
        )
