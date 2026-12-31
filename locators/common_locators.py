class HeaderLocators:
    TITLE = "[data-test='title']"
    CART_LINK = "[data-test='shopping-cart-link']"
    CART_BADGE = "[data-test='shopping-cart-badge']"


class ItemLocators:
    """Product fields shared by inventory, detail, cart and checkout pages."""
    NAME = "[data-test='inventory-item-name']"
    DETAIL_NAME = "[data-test='inventory-item-name']"
    DESCRIPTION = "[data-test='inventory-item-desc']"
    PRICE = "[data-test='inventory-item-price']"
    BUTTON_ROLE = "button"
    ADD_TO_CART_NAME = "Add to cart"
    REMOVE_NAME = "Remove"
