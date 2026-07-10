import random

choices = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0

while True:
    player = input("\nEnter Rock, Paper or Scissors (quit to exit): ").lower()

    if player == "quit":
        break

    if player not in choices:
        print("Invalid choice!")
        continue

    computer = random.choice(choices)

    print("Computer:", computer)

    if player == computer:
        print("Draw!")

    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You Win!")
        player_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    print("\nScore")
    print("Player:", player_score)
    print("Computer:", computer_score)

print("\nFinal Score")
print("Player:", player_score)
print("Computer:", computer_score)

if player_score > computer_score:
    print("🏆 Overall Winner: You")
elif computer_score > player_score:
    print("🏆 Overall Winner: Computer")
else:
    print("🤝 Overall Match Draw")