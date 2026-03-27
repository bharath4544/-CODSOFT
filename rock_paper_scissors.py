# ============================================================
# TASK 4 - ROCK PAPER SCISSORS GAME
# CodSoft Python Programming Internship
# ============================================================

import random

CHOICES = ["rock", "paper", "scissors"]

EMOJI = {
    "rock":     "🪨",
    "paper":    "📄",
    "scissors": "✂️"
}

def get_winner(user, computer):
    """Returns 'user', 'computer', or 'tie'."""
    if user == computer:
        return "tie"
    winning_combos = {
        ("rock", "scissors"),
        ("scissors", "paper"),
        ("paper", "rock"),
    }
    if (user, computer) in winning_combos:
        return "user"
    return "computer"

def get_user_choice():
    print("\nYour choices:")
    for i, choice in enumerate(CHOICES, 1):
        print(f"  {i}. {EMOJI[choice]}  {choice.capitalize()}")
    while True:
        raw = input("\nEnter your choice (1/2/3 or name): ").strip().lower()
        if raw in ["1", "rock"]:
            return "rock"
        elif raw in ["2", "paper"]:
            return "paper"
        elif raw in ["3", "scissors"]:
            return "scissors"
        else:
            print("Invalid input. Please enter 1, 2, 3, rock, paper, or scissors.")

def display_round(user_choice, computer_choice, result, scores):
    print("\n" + "-" * 40)
    print(f"  You chose    : {EMOJI[user_choice]}  {user_choice.capitalize()}")
    print(f"  Computer chose: {EMOJI[computer_choice]}  {computer_choice.capitalize()}")
    print("-" * 40)

    if result == "tie":
        print("  It's a TIE! 🤝")
    elif result == "user":
        print("  You WIN! 🎉")
    else:
        print("  Computer WINS! 🤖")

    print(f"\n  Score → You: {scores['user']}  |  Computer: {scores['computer']}  |  Ties: {scores['tie']}")
    print("-" * 40)

def play_game():
    print("=" * 40)
    print("      ROCK  PAPER  SCISSORS")
    print("=" * 40)

    scores = {"user": 0, "computer": 0, "tie": 0}
    round_num = 0

    while True:
        round_num += 1
        print(f"\n--- Round {round_num} ---")

        user_choice     = get_user_choice()
        computer_choice = random.choice(CHOICES)
        result          = get_winner(user_choice, computer_choice)

        scores[result] += 1
        display_round(user_choice, computer_choice, result, scores)

        play_again = input("\nPlay another round? (y/n): ").strip().lower()
        if play_again not in ["y", "yes"]:
            break

    # Final summary
    print("\n" + "=" * 40)
    print("         GAME OVER — FINAL SCORE")
    print("=" * 40)
    print(f"  Rounds played : {round_num}")
    print(f"  Your wins     : {scores['user']}")
    print(f"  Computer wins : {scores['computer']}")
    print(f"  Ties          : {scores['tie']}")
    print("=" * 40)

    if scores["user"] > scores["computer"]:
        print("  Overall: YOU WIN! 🏆")
    elif scores["computer"] > scores["user"]:
        print("  Overall: Computer wins. Better luck next time!")
    else:
        print("  Overall: It's a draw!")

    print("\nThanks for playing. Goodbye!\n")

if __name__ == "__main__":
    play_game()
