import random

secret_number=random.randint(1,100)

attempt=0
print("welcome to thenumber guessing game")
print("I have selected a number between 1-100")

while True:
    guess=int(input("enter your guess"))
    attempt+=1

    if guess>secret_number:
        print("too high! try again")

    elif guess < secret_number:
        print("📉 Too low! Try again.")

    else:
        print(f"🎉 Congratulations! You guessed the number in {attempt} attempts.")
        break