"""Count vowels in a piece of text."""

text = input("Enter text: ").lower()
vowels = "aeiou"
counts = {vowel: text.count(vowel) for vowel in vowels}

print("Vowel counts:", counts)
print("Total vowels:", sum(counts.values()))
