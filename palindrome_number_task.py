#!/usr/bin/env python3
"""★ Завдання 7 — Palindrome Number
Користувач вводить число, програма перевіряє чи є воно паліндромом.
"""

def is_palindrome(n: int) -> bool:
    original = str(n)
    return original == original[::-1]

def main():
    print("★ Завдання 7 — Palindrome Number")

    while True:
        try:
            num = int(input("Введіть число: "))
            break
        except ValueError:
            print("Помилка! Введіть ціле число!")

    if is_palindrome(num):
        print(f"Число {num} є паліндромом.")
    else:
        print(f"Число {num} НЕ є паліндромом.")

if __name__ == "__main__":
    main()
