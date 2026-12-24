class Home_page_locators:

    HOMEPAGE_TITLE = "[data-test='title']"
    HOMEPAGE_MENU = "#react-burger-menu-btn"


    # Menu
    MENU_ITEMS = ".bm-item-list a" #.classname with a tag - gives all a tag elements.
    ALL_ITEMS = "[data-test='inventory-sidebar-link']"
    DYNAMIC_CATALOG = "[data-test='dynamic-catalog-sidebar-link']"
    DYNAMIC_SUBMENU_ITEMS = "#dynamic_catalog_submenu a"
    ABOUT = "[data-test='about-sidebar-link']"
    LOGOUT = "[data-test='logout-sidebar-link']"
    RESET_APP_STATE = "[data-test='reset-sidebar-link']"

    # Header
    SHOPPING_CART = "[data-test='shopping-cart-link']"
    CART_BADGE = "[data-test='shopping-cart-badge']"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    MENU_ITEMS_CLOSE = ("button", "Close Menu")
        #"#react-burger-cross-btn"

    LAZY_LOAD = "[data-test='dynamic-catalog-lazy-load-link']"
    SPINNER = "[data-test='dynamic-catalog-spinner-link']"
    SLIDER = "[data-test='dynamic-catalog-slider-link']"





