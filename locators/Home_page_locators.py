from typing import Literal


class Home_page_locators:

    HOMEPAGE_TITLE = "[data-test='title']"
    HOMEPAGE_MENU = "#react-burger-menu-btn"
    MENU_ITEMS = ".bm-item-list a"
    ALL_ITEMS = "[data-test='inventory-sidebar-link']"
    DYNAMIC_CATALOG = "[data-test='dynamic-catalog-sidebar-link']"
    DYNAMIC_SUBMENU_ITEMS = "#dynamic_catalog_submenu a"
    ABOUT = "[data-test='about-sidebar-link']"
    LOGOUT = "[data-test='logout-sidebar-link']"
    RESET_APP_STATE = "[data-test='reset-sidebar-link']"
    SHOPPING_CART = "[data-test='shopping-cart-link']"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    MENU_ITEMS_CLOSE = ("button", "Close Menu")
    LAZY_LOAD = "[data-test='dynamic-catalog-lazy-load-link']"
    SPINNER = "[data-test='dynamic-catalog-spinner-link']"
    SLIDER = "[data-test='dynamic-catalog-slider-link']"
    PRODUCT_NAMES = "[data-test='inventory-item-name']"
    PRODUCT_CARDS = "[data-test='inventory-item']"
    GENERATE_PDF = '[data-test="generate-pdf-order"]'
