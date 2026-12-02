"""Perform a basic format check on an email address."""
import re

EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

def is_valid_email(address):
    return bool(EMAIL_PATTERN.fullmatch(address.strip()))

def main():
    address = input("Email address: ")
    print("Looks valid." if is_valid_email(address) else "Invalid email format.")

if __name__ == "__main__":
    main()
