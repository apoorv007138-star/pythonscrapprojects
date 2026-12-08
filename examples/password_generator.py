"""Generate a random password using letters, digits, and symbols."""

import secrets
import string


def generate_password(length=12):
    if length < 4:
        raise ValueError("Password length must be at least 4.")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))


if __name__ == "__main__":
    print("Generated password:", generate_password())
