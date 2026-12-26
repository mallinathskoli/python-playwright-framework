from locators.Home_page_locators import Home_page_locators

VALID_USER = { "username": "standard_user", "password": "secret_sauce"}

INVALID_USER = [
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
    ("standard_user", "", "Password is required"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "standard_password", "Username and password do not match any user in this service"),
    ("wrong_username", "secret_sauce", "Username and password do not match any user in this service"),
    ("", "", "Username is required")
]

SUBMENU_OPTIONS = [
    (Home_page_locators.LAZY_LOAD, "Dynamic Catalog - Lazy Load"),
    (Home_page_locators.SPINNER, "Dynamic Catalog - Spinner"),
    (Home_page_locators.SLIDER, "Dynamic Catalog - Slider"),
]

SUBMENU_NAMES = ["Lazy Load", "Spinner", "Slider"]

