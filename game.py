import random
import sqlite3
from datetime import datetime

conn = sqlite3.connect("game.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS game_results (

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_choice TEXT,
    computer_choice TEXT,
    result TEXT,
    played_at TEXT
)
""")
conn.commit()
user_wins = 0
computer_wins = 0

options = ["rock", "paper", "scissors"]

while True:
    user_input = input("Type Rock / Paper / Scissors or Q to quit: ").lower()

    if user_input == "q":
        break

    if user_input not in options:
        print("Invalid choice. Please type rock, paper, or scissors.")
        continue

    computer_pick = random.choice(options)
    print(f"Computer picked: {computer_pick}")

    if user_input == computer_pick:
        result ="draw!"
        print("It's a draw!")


    elif (
        (user_input == "rock" and computer_pick == "scissors") or
        (user_input == "paper" and computer_pick == "rock") or
        (user_input == "scissors" and computer_pick == "paper")
    ):
        result ="won!"
        print("🎉 You won!")
        user_wins += 1

    else:
        result ="lost"
        print("You lost!")
        computer_wins += 1
    cur.execute("""
        INSERT INTO game_results (user_choice, computer_choice, result, played_at)
        VALUES (?, ?, ?, ?)
    """, (user_input, computer_pick, result, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    conn.commit()
print("\nFinal Score")
print(f"You won {user_wins} times")
print(f"Computer won {computer_wins} times")
print("Thanks for playing")
