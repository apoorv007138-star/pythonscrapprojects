"""Check whether a phrase reads the same forwards and backwards."""
import re

def is_palindrome(text):
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]

def main():
    phrase = input("Enter a word or phrase: ")
    if not phrase.strip():
        print("Please enter some text.")
    elif is_palindrome(phrase):
        print("It's a palindrome!")
    else:
        print("It's not a palindrome.")

if __name__ == "__main__":
    main()
