"""A tiny multiple-choice quiz for Python beginners."""
QUESTIONS = [
    ("Which keyword defines a function?", ["A) func", "B) def", "C) function"], "B"),
    ("Which type stores key-value pairs?", ["A) list", "B) tuple", "C) dict"], "C"),
    ("What does len() return?", ["A) Number of items", "B) Last item", "C) Data type"], "A"),
    ("Which value represents no value?", ["A) 0", "B) None", "C) False"], "B"),
]

def run_quiz():
    score = 0
    for question, options, answer in QUESTIONS:
        print("\n" + question)
        print("\n".join(options))
        if input("Your answer: ").strip().upper() == answer:
            print("Correct!")
            score += 1
        else:
            print(f"Not quite. Correct answer: {answer}")
    print(f"\nFinal score: {score}/{len(QUESTIONS)}")

if __name__ == "__main__":
    run_quiz()
