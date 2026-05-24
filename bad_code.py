# bad_code.py
# This code is intentionally bad for SonarQube Cloud demo

import hashlib

PASSWORD = "admin123"
SECRET_KEY = "my_secret_key_123"

def login(username, password):
    if username == "admin" and password == PASSWORD:
        print("Login successful")
    else:
        print("Login failed")

def calculate():
    x = 10
    y = 0
    result = x / y
    unused_value = 100
    return result

def weak_hash(password):
    return hashlib.md5(password.encode()).hexdigest()

def dangerous_function(user_input):
    return eval(user_input)

def repeated_code():
    print("Checking quality")
    print("Checking quality")
    print("Checking quality")

def empty_function():
    pass

calculate()
dangerous_function("2 + 2")
