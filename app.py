import random

print("🎮 Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("\nEnter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("📉 Too low! Try again.")

        elif guess > secret_number:
            print("📈 Too high! Try again.")

        else:
            print("\n🎉 Congratulations!")
            print(f"The number was {secret_number}.")
            print(f"You guessed it in {attempts} attempts!")
            break

    except ValueError:
        print("⚠️ Please enter a valid number.")

print("\nThanks for playing! 👋")