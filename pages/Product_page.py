
class ProductPage:
    def __init__(self, page):
        self.name = page.locator('[data-test="inventory-item-name"]')
        self.description = page.locator('[data-test="inventory-item-desc"]')
        self.price = page.locator('[data-test="inventory-item-price"]')
        self.back_button = page.locator('[data-test="back-to-products"]')