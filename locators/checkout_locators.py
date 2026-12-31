class Checkout_Locators:

    # Customer information
    FIRST_NAME = "[data-test='firstName']"
    LAST_NAME = "[data-test='lastName']"
    POSTAL_CODE = "[data-test='postalCode']"
    CONTINUE = "[data-test='continue']"

    # Error message
    ERROR = "[data-test='error']"
    ERROR_CROSS_BUTTON = "[data-test='error-button']"

    # Checkout overviewthe
    CHECKOUT_ITEM_NAME = "[data-test='inventory-item-name']"
    ITEM_PRICES = "[data-test='inventory-item-price']"
    ITEM_TOTAL = "[data-test='subtotal-label']"
    TAX = "[data-test='tax-label']"
    TOTAL = "[data-test='total-label']"
    FINISH = "[data-test='finish']"
    ITEM_DESC = '[data-test="inventory-item-desc"]'

    # Checkout complete
    SUCCESS_STATE = "[data-test='complete-header']"
    GENERATE_PDF = "[data-test='generate-pdf-order']"
    BACK_TO_HOME = "[data-test='back-to-products']"