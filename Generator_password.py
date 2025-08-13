import random
import string

def generate_password(lenght, use_letters=True, use_digits=True, use_symbols=True):
    characters = ""

    if use_letters:
        characters += string.ascii_letters
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        return "Error: nothing selected!"

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("=== Password Generator ===")
length = int(input("Password lenght: "))
letters = bool(int(input("Letter? (1 — да, 0 — нет): ")))
digits = bool(int(input("Numbers? (1 — да, 0 — нет): ")))
symbols = bool(int(input("Symbol? (1 — да, 0 — нет): ")))

result = generate_password(length, letters, digits, symbols)
print("You password:", result)