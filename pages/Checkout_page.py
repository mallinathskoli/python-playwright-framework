class CheckoutPage:
    def __init__(self, page):
        self.page = page
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.error = page.locator('[data-test="error"]')
        self.prices = page.locator('[data-test="inventory-item-price"]')
        self.item_total = page.locator('[data-test="subtotal-label"]')
        self.tax = page.locator('[data-test="tax-label"]')
        self.total = page.locator('[data-test="total-label"]')
        self.complete_header = page.locator('[data-test="complete-header"]')

    def fill_info(self, first, last, zip_code):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(zip_code)

    def submit_info(self, first, last, zip_code):
        self.fill_info(first, last, zip_code)
        self.continue_button.click()

    @staticmethod
    def _amount(locator):
        return float(locator.inner_text().split("$")[1])

    def get_item_total(self):
        return self._amount(self.item_total)

    def get_tax(self):
        return self._amount(self.tax)

    def get_total(self):
        return self._amount(self.total)

    def sum_of_item_prices(self):
        return sum(float(p.replace("$", "")) for p in self.prices.all_inner_texts())