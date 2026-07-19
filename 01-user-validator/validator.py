import re

users = [
    {
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "password": "Password123",
        "age": 28
    },
    {
        "name": "",
        "email": "bob@example.com",
        "password": "SecurePass1",
        "age": 35
    },
    {
        "name": "Charlie Brown",
        "email": "charlie.example.com",
        "password": "Password123",
        "age": 30
    },
    {
        "name": "Diana Prince",
        "email": "diana@@example.com",
        "password": "WonderWoman1",
        "age": 32
    },
    {
        "name": "Ethan Murphy",
        "email": "ethan@example",
        "password": "Password123",
        "age": 27
    },
    {
        "name": "Fiona Kelly",
        "email": "fiona@example.com",
        "password": "short",
        "age": 26
    },
    {
        "name": "George Smith",
        "email": "george@example.com",
        "password": "NoNumbers",
        "age": 40
    },
    {
        "name": "Hannah Wilson",
        "email": "hannah@example.com",
        "password": "Hannah123",
        "age": 16
    },
    {
        "name": "Ian O'Brien",
        "email": "ian@example.com",
        "password": "Ian12345",
        "age": "twenty"
    },
    {
        "name": "Jane Doe",
        "email": "janeexample.com",
        "password": "abc",
        "age": 15
    }
]

def validate_user(user):
    validators = [
        validate_name(user.get("name")),
        validate_email(user.get("email")),
        validate_password(user.get("password")),
        validate_age(user.get("age"))
    ]

    return [error for error in validators if error]
        
        
def validate_name(name):
    error = ""
    if not name:
        error = "name is required"
    return error

def validate_email(email):
    error = ""
    if not email:
        error = "email is required"
    elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        error = "invalid email"
    return error

def validate_password(password):
    error = ""
    if not password:
        error = "password is required"
    elif len(password) < 8:
        error = "password is too short"
    elif not any(character.isdigit() for character in password):
        error = "password must contain a number"
    return error
    
def validate_age(age):
    error = ""

    if not age:
        return "age is required"
    
    try:
        age = int(age)
    except ValueError:
        return "Age must be a number"

    if age < 18:
        error = "user is underage"
    return error
    
    
for user in users:
    print(user.get("name"))

    errors = validate_user(user)

    if errors:
        for error in errors:
            print("-", error)
    else:
        print("User is valid")