
class Home_locators:
        # Header
        HOMEPAGE_TITLE = "[data-test='title']"
        SHOPPING_CART = "[data-test='shopping-cart-link']"
        CART_BADGE = "[data-test='shopping-cart-badge']"

        # Menu
        HOMEPAGE_MENU = "#react-burger-menu-btn"
        MENU_ITEMS = ".bm-item-list a"
        MENU_ITEMS_CLOSE = ("button", "Close Menu")
        ALL_ITEMS = "[data-test='inventory-sidebar-link']"
        ABOUT = "[data-test='about-sidebar-link']"
        LOGOUT = "[data-test='logout-sidebar-link']"
        RESET_APP_STATE = "[data-test='reset-sidebar-link']"

        # Dynamic catalog submenu
        DYNAMIC_CATALOG = "[data-test='dynamic-catalog-sidebar-link']"
        DYNAMIC_SUBMENU_ITEMS = "#dynamic_catalog_submenu a"
        LAZY_LOAD = "[data-test='dynamic-catalog-lazy-load-link']"
        SPINNER = "[data-test='dynamic-catalog-spinner-link']"
        SLIDER = "[data-test='dynamic-catalog-slider-link']"

        # Products
        SORT_DROPDOWN = "[data-test='product-sort-container']"
        PRODUCT_CARDS = "[data-test='inventory-item']"
        PRODUCT_NAMES = "[data-test='inventory-item-name']"
        PRODUCT_PRICES = "[data-test='inventory-item-price']"
        PRODUCT_DESCRIPTION = "[data-test='inventory-item-desc']"
        PRODUCT_IMAGE = ".inventory_item_img img"

        PAGE_TITLE = '[data-test="title"]'
        INVENTORY_ITEMS = '[data-test="inventory-item"]'
        PRODUCT_IMAGES = '.inventory_item_img img'
        MENU_BUTTON = '#react-burger-menu-btn'

