from typing import Literal

class Cart_Locators:

    #Buttons (role and names)
    BUTTON_ROLE: Literal["button"] = "button"
    ADD_TO_CART_NAME = "Add to cart"
    REMOVE_NAME = "Remove"
    SHOPPING_CART = "[data-test='shopping-cart-link']"

    #Cart
    CART_ITEMS = ".cart_item"
    CHECKOUT = "[data-test='checkout']"

    #Checkout: your information
    FIRST_NAME = "[data-test='firstName']"
    LAST_NAME = "[data-test='lastName']"
    POSTAL_CODE = "[data-test='postalCode']"
    CONTINUE = "[data-test='continue']"
    ERROR = "[data-test='error']"
    ERROR_CROSS_BUTTON = "[data-test='error-button']"

    #Checkout: overview
    CHECKOUT_ITEM_NAME = "[data-test='inventory-item-name']"
    FINISH = "[data-test='finish']"

    # Checkout: complete
    SUCCESS_STATE = "[data-test='complete-header']"
    GENERATE_PDF = "[data-test='generate-pdf-order']"
    BACK_TO_HOME = "[data-test='back-to-products']"



