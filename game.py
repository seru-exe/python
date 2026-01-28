import random
import os
import json

# --- FILE SETUP ---
score_file = "highscores.json"

def load_scores():
    if os.path.exists(score_file):
        with open(score_file, "r") as f:
            return json.load(f)
    return {"Easy": 99, "Medium": 99, "Hard": 99}

def save_scores(scores):
    with open(score_file, "w") as f:
        json.dump(scores, f)

# --- MAIN GAME ENGINE ---
high_scores = load_scores()

while True:  # The "Play Again" Loop starts here
    print("\n" + "=" * 30)
    print("   ULTIMATE GUESSER V4.0   ")
    print("=" * 30)
    print(f"RECORDS -> Easy: {high_scores['Easy']} | Medium: {high_scores['Medium']} | Hard: {high_scores['Hard']}")
    print("-" * 30)

    # 1. DIFFICULTY SELECTION
    print("Select Difficulty (or type 'Q' to quit):")
    print("1. Easy (1-20) | 2. Medium (1-100) | 3. Hard (1-500)")
    
    choice = input("> ").strip().lower()
    
    if choice == 'q':
        print("Thanks for playing! Goodbye.")
        break # Breaks the "Play Again" loop

    if choice == "1":
        limit, max_lives, level = 20, 10, "Easy"
    elif choice == "3":
        limit, max_lives, level = 500, 5, "Hard"
    else:
        limit, max_lives, level = 100, 7, "Medium"

    secret_number = random.randint(1, limit)
    attempts = 0
    win = False

    # 2. INTERNAL GAME LOOP
    while attempts < max_lives:
        print(f"\n[{level}] Lives: {max_lives - attempts}")
        try:
            guess = int(input(f"Guess (1-{limit}): "))
        except ValueError:
            print("❌ Invalid input! Numbers only.")
            continue

        attempts += 1
        distance = abs(secret_number - guess)

        if guess == secret_number:
            print(f"⭐ WINNER! You beat {level} in {attempts} tries!")
            win = True
            if attempts < high_scores[level]:
                print(f"🏆 NEW RECORD for {level}!")
                high_scores[level] = attempts
                save_scores(high_scores)
            break
        
        # Feedback
        hint = "Boiling!" if distance <= 5 else "Warm" if distance <= 15 else "Cold"
        direction = "Too low" if guess < secret_number else "Too high"
        print(f"{direction}! ({hint})")

    if not win:
        print(f"\n💀 GAME OVER. The number was {secret_number}.")

    # 3. ASK TO RESTART
    play_again = input("\nPlay again? (y/n): ").lower()
    if play_again != 'y':
        print("See you next time!")
        break