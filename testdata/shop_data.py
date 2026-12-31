from testdata.error_messages import (
    FIRST_NAME_MISSING_ERROR,
    LAST_NAME_MISSING_ERROR,
    POSTAL_CODE_MISSING_ERROR
)

# Products
BIKE_LIGHT = "Sauce Labs Bike Light"
BOLT_SHIRT = "Sauce Labs Bolt T-Shirt"
ONESIE = "Sauce Labs Onesie"
RED_SHIRT = "Test.allTheThings() T-Shirt (Red)"
BACKPACK = "Sauce Labs Backpack"
FLEECE = "Sauce Labs Fleece Jacket"

PRODUCTS = [
    BIKE_LIGHT,
    BOLT_SHIRT,
    ONESIE,
    RED_SHIRT,
    BACKPACK,
    FLEECE
]

# Product images
IMAGES = {
    BIKE_LIGHT: "bike-light",
    BOLT_SHIRT: "bolt-shirt",
    ONESIE: "red-onesie",
    RED_SHIRT: "red-tatt",
    BACKPACK: "sauce-backpack",
    FLEECE: "sauce-pullover"
}

# Customer information
CUSTOMER = {
    "first": "MSK",
    "last": "K",
    "zip": "420013"
}

# Checkout validation data
CHECKOUT_ERRORS = [
    ("", "Koli", "421503", FIRST_NAME_MISSING_ERROR),
    ("Mallinath", "", "421503", LAST_NAME_MISSING_ERROR),
    ("Mallinath", "Koli", "", POSTAL_CODE_MISSING_ERROR)
]
