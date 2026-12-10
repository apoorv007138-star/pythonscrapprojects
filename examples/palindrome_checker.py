"""Check whether a word or phrase reads the same backwards."""

text = input("Enter a word or phrase: ")
cleaned = "".join(char.lower() for char in text if char.isalnum())

if cleaned and cleaned == cleaned[::-1]:
    print("That's a palindrome!")
else:
    print("That's not a palindrome.")
