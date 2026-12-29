
VALID_USER = { "username": "standard_user", "password": "secret_sauce"}

INVALID_USER = [
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
    ("standard_user", "", "Password is required"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "standard_password", "Username and password do not match any user in this service"),
    ("wrong_username", "secret_sauce", "Username and password do not match any user in this service"),
    ("", "", "Username is required")
]

STANDARD_PASSWORD = "secret_sauce"

LOCKED_OUT_USER = {
    "username": "locked_out_user",
    "password": STANDARD_PASSWORD,
    "error":"Epic sadface: Sorry, this user has been locked out."
}

PROBLEM_USER = {
    "username": "problem_user",
    "password": STANDARD_PASSWORD,
}

PERFORMANCE_GLITCH_USER = {
    "username": "performance_glitch_user",
    "password": STANDARD_PASSWORD,
}

ERROR_USER = {
    "username": "error_user",
    "password": STANDARD_PASSWORD,
}

VISUAL_USER = {
    "username": "visual_user",
    "password": STANDARD_PASSWORD,
}

SPECIAL_USERS = [
    LOCKED_OUT_USER,
    PROBLEM_USER,
    PERFORMANCE_GLITCH_USER,
    ERROR_USER,
    VISUAL_USER,
]
