"""Count words and characters in a line of text."""

text = input("Enter some text: ")
words = text.split()

print("Word count:", len(words))
print("Character count:", len(text))
print("Characters without spaces:", len(text.replace(" ", "")))
