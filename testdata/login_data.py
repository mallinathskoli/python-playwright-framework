
VALID_USER = { "username": "standard_user", "password": "secret_sauce"}

INVALID_USER = [
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
    ("standard_user", "", "Password is required"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "standard_password", "Username and password do not match any user in this service"),
    ("wrong_username", "secret_sauce", "Username and password do not match any user in this service"),
    ("", "", "Username is required")
]

