"""A tiny shopping list manager that runs in the terminal."""

items = []

while True:
    command = input("Add an item (or type 'done'): ").strip()
    if command.lower() == "done":
        break
    if command:
        items.append(command)
        print(f"Added: {command}")

print("\nShopping list:")
for number, item in enumerate(items, start=1):
    print(f"{number}. {item}")
