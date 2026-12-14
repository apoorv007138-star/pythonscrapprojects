"""Perform a simple check for a likely email address format."""

email = input("Enter an email address: ").strip()

has_one_at = email.count("@") == 1
if has_one_at:
    username, domain = email.split("@")
    looks_valid = bool(username and "." in domain and not domain.startswith(".") and not domain.endswith("."))
else:
    looks_valid = False

print("Looks like a valid email." if looks_valid else "That email format looks incorrect.")
