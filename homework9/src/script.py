#!/usr/bin/env python3
import random


def get_guess():
    """Отримує від користувача припущення і перевіряє, що це ціле число."""
    while True:
        try:
            return int(input("Введіть ваше число (1-100): "))
        except ValueError:
            print("Будь ласка, введіть ціле число.")


def play_game():
    secret_number = random.randint(1, 100)
    max_attempts = 5

    print("Я загадав число від 1 до 100.")
    print(f"У вас є {max_attempts} спроб, щоб його відгадати.")

    for attempt in range(1, max_attempts + 1):
        print(f"\nСпроба {attempt} з {max_attempts}")
        guess = get_guess()

        if guess == secret_number:
            print("Вітаємо! Ви вгадали число.")
            return
        elif guess > secret_number:
            print("Забагато")
        else:
            print("Замало")

    print(f"На жаль, спроби закінчилися. Загадане число було {secret_number}")


if __name__ == "__main__":
    play_game()
