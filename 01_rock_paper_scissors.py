import random

CHOICES = {
    "1": "Rock",
    "2": "Paper",
    "3": "Scissors"
}

def get_player_choice():
    while True:
        print("\nChoose:")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")
        choice = input("Your choice (1-3): ").strip()

        if choice in CHOICES:
            return choice

        print("Invalid choice! Please enter a number from 1 to 3.")

def decide_winner(player, computer):
    if player == computer:
        return "tie"
    if (player == "1" and computer == "3") or \
       (player == "2" and computer == "1") or \
       (player == "3" and computer == "2"):
        return "player"
    return "computer"

def main():
    player_score = 0
    computer_score = 0

    print("=== ROCK PAPER SCISSORS ===")

    while True:
        player = get_player_choice()
        computer = str(random.randint(1, 3))

        print(f"\nYou chose: {CHOICES[player]}")
        print(f"Computer chose: {CHOICES[computer]}")

        result = decide_winner(player, computer)

        if result == "tie":
            print("It's a tie!")
        elif result == "player":
            print("You win this round!")
            player_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        print(f"Score: You {player_score} - {computer_score} Computer")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break

    print("\nThanks for playing!")
    print(f"Final score: You {player_score} - {computer_score} Computer")

if __name__ == "__main__":
    main()
