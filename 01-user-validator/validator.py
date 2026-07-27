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

class User:
    
    def __init__(
        self,
        name: str,
        email: str,
        password: str,
        age: int
    ):
        self.name = name
        self.email = email
        self.password = password
        self.age = age

def validate_user(user: dict) -> list[str]:
    errors = []

    validators = [
        (validate_name, user.get("name")),
        (validate_email, user.get("email")),
        (validate_password, user.get("password")),
        (validate_age, user.get("age")),
    ]

    for validator, value in validators:
        try:
            validator(value)
        except ValueError as error:
            errors.append(str(error))

    return errors     
            
def validate_name(name: str) -> None:
    if not name:
        raise ValueError("name is required")

def validate_email(email: str) -> None:
    if not email:
        raise ValueError("email is required")
    elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        raise ValueError("invalid email")

def validate_password(password: str) -> None:
    if not password:
        raise ValueError("password is required")
    elif len(password) < 8:
        raise ValueError("password is too short")
    elif not any(character.isdigit() for character in password):
        raise ValueError("password must contain a number")

def validate_age(age: int) -> None:
    if not age:
        raise ValueError("age is required")
    try:
        age = int(age)
    except ValueError as error:
        raise ValueError("Age must be a number") from error

    if age < 18:
        raise ValueError("user is underage")    
    
# validate user dict    
for user_data in users:

    errors = validate_user(user_data)

    if errors:
        print(f"Invalid user: {user_data.get('name', 'Unknown')}")

        for error in errors:
            print(f"- {error}")

    else:
        current_user = User(**user_data)
        print(f"Created user: {current_user.name}")

