import os
from dotenv import load_dotenv
load_dotenv()

# Application configuration
BASE_URL = os.getenv("BASE_URL")

if not BASE_URL:
    raise ValueError("BASE_URL is missing from .env file")

ABOUT_URL = os.getenv("ABOUT_URL", "https://saucelabs.com/")
BACK_URL = os.getenv(
    "BACK_URL",
    "https://www.saucedemo.com/inventory.html"
)

# Expected page titles
LOGIN_TITLE = os.getenv("LOGIN_TITLE", "Swag Labs")
LOGGED_IN_TITLE = os.getenv("LOGGED_IN_TITLE", "Products")
LAZYLOAD_TITLE = os.getenv("LAZYLOAD_TITLE")

# Checkout test data
FIRSTNAME = os.getenv("FIRSTNAME", "Test")
LASTNAME = os.getenv("LASTNAME", "User")
POSTAL = os.getenv("POSTAL", "400001")

# Expected checkout result
SUCC_STATE = os.getenv(
    "SUCC_STATE",
    "Thank you for your order!"
)
