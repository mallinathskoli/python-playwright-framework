from locators import Checkout_page_locators

C = Checkout_page_locators.Checkout_Locators

class CheckoutPage:
    def __init__(self, page):
        self.page = page
        self.first_name = page.locator(C.FIRST_NAME)
        self.last_name = page.locator(C.LAST_NAME)
        self.postal_code = page.locator(C.POSTAL_CODE)
        self.continue_button = page.locator(C.CONTINUE)
        self.finish_button = page.locator(C.FINISH)
        self.error = page.locator(C.ERROR)
        self.prices = page.locator(C.ITEM_PRICES)
        self.item_total = page.locator(C.ITEM_TOTAL)
        self.tax = page.locator(C.TAX)
        self.total = page.locator(C.TOTAL)
        self.complete_header = page.locator(C.SUCCESS_STATE)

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