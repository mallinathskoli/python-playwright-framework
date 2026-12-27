
BIKE_LIGHT = "Sauce Labs Bike Light"
BOLT_SHIRT = "Sauce Labs Bolt T-Shirt"
ONESIE = "Sauce Labs Onesie"
RED_SHIRT = "Test.allTheThings() T-Shirt (Red)"
BACKPACK = "Sauce Labs Backpack"
FLEECE = "Sauce Labs Fleece Jacket"

PRODUCTS = [BIKE_LIGHT, BOLT_SHIRT, ONESIE, RED_SHIRT, BACKPACK, FLEECE]

IMAGES = {
    BIKE_LIGHT: "bike-light", BOLT_SHIRT: "bolt-shirt", ONESIE: "red-onesie",
    RED_SHIRT: "red-tatt", BACKPACK: "sauce-backpack", FLEECE: "sauce-pullover",
}

CUSTOMER = {"first": "Test", "last": "User", "zip": "421503"}
CHECKOUT_ERRORS = [
    ("", "User", "421503", "Error: First Name is required"),
    ("Test","", "421503", "Error: Last Name is required"),
    ("Test", "User","", "Error: Postal Code is required"),
]