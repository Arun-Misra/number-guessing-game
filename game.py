import random
import time

def single_player():
    level = input("Choose difficulty (easy/medium/hard): ").lower()
    if level == "easy":
        max_num = 5
        attempts = 3
    elif level == "medium":
        max_num = 10
        attempts = 7
    else:
        max_num = 20
        attempts = 10

    score = 0
    high_score = 0

    while True:
        secret = random.randint(1, max_num)
        print("New Round (Single Player)")

        remaining = attempts
        while remaining > 0:
            guess = input(f"Enter your guess ({remaining} attempts left): ")
            if not guess.isdigit():
                print("Invalid, give digit")
                continue

            guess = int(guess)
            if guess == secret:
                score += 1
                print("Good Job")
                if score > high_score:
                    high_score = score
                break
            elif guess < secret:
                print("Number to be guessed is larger")
            else:
                print("Number to be guessed is smaller")

            remaining -= 1
            time.sleep(0.5)
        else:
            print("Out Of Attempts")
            score = 0

        again = input("Play again? (yes/no): ").lower()
        if again != "yes":
            print("Bye bye")
            break

def two_player():
    player1_score = 0
    player2_score = 0
    round_number = 1

    while True:
        print(f"\n--- Round {round_number} (Two Player) ---")

        if round_number % 2 == 1:
            setter = "Player 1"
            guesser = "Player 2"
        else:
            setter = "Player 2"
            guesser = "Player 1"

        secret = input(f"{setter}, enter a secret number: ")
        while not secret.isdigit():
            secret = input("Invalid, enter a digit: ")
        secret = int(secret)
        attempts = 7

        print("\n" * 50)
        print(f"{guesser}, it's your turn to guess!")

        remaining = attempts
        winner = None

        while remaining > 0:
            guess = input(f"{guesser}, enter your guess ({remaining} attempts left): ")
            if not guess.isdigit():
                print("Invalid, give digit")
                continue

            guess = int(guess)
            if guess == secret:
                print("Good Job")
                winner = guesser
                if guesser == "Player 1":
                    player1_score += 1
                else:
                    player2_score += 1
                break
            elif guess < secret:
                print("Number to be guessed is larger")
            else:
                print("Number to be guessed is smaller")

            remaining -= 1
            time.sleep(0.5)
        else:
            print("Out Of Attempts")
            winner = setter
            if setter == "Player 1":
                player1_score += 1
            else:
                player2_score += 1

        print(f"Scoreboard: Player 1 = {player1_score} | Player 2 = {player2_score}")

        again = input("Play another round? (yes/no): ").lower()
        if again != "yes":
            print("Bye bye")
            break

        round_number += 1

def versus_mode():
    player1_score = 0
    player2_score = 0

    while True:
        print("New Round (Versus Mode)")
        secret = random.randint(1, 9)
        attempts = 5
        print("Both players must guess the same hidden digit (1-9)!")

        remaining = attempts
        winner = None

        while remaining > 0:
          
            g1 = input(f"Player 1, enter your guess ({remaining} attempts left): ")
            if not g1.isdigit():
                print("Invalid input for Player 1")
            else:
                if int(g1) == secret:
                    winner = "Player 1"
                    player1_score += 1
                    break

        
            g2 = input(f"Player 2, enter your guess ({remaining} attempts left): ")
            if not g2.isdigit():
                print("Invalid input for Player 2")
            else:
                if int(g2) == secret:
                    winner = "Player 2"
                    player2_score += 1
                    break

            remaining -= 1
            time.sleep(0.5)
        else:
            print("Out of attempts! Nobody guessed it.")

        if winner:
            print(f"{winner} guessed the number! 🎉")
        print(f"The secret number was {secret}")

        print(f"Scoreboard: Player 1 = {player1_score} | Player 2 = {player2_score}")

        again = input("Play again? (yes/no): ").lower()
        if again != "yes":
            print("Bye bye")
            break

def multi_player():
    num_players = int(input("How many players? "))
    players = []

    for i in range(num_players):
        name = input(f"Enter name for Player {i+1}: ")
        players.append(name)

    scores = {player: 0 for player in players}

    round_number = 1

    while True:
        print(f"\n--- Round {round_number} ---")

        setter_index = (round_number - 1) % num_players
        setter = players[setter_index]

        guessers = [p for p in players if p != setter]

        secret = input(f"{setter}, enter a secret number: ")
        while not secret.isdigit():
            secret = input("Invalid, enter a digit: ")
        secret = int(secret)
        attempts = 5


        print("\n" * 50)
        print(f"Guessers: {', '.join(guessers)} — try to find the number!")

        remaining = attempts
        winner = None

        while remaining > 0:
            for guesser in guessers:
                guess = input(f"{guesser}, enter your guess ({remaining} attempts left): ")
                if not guess.isdigit():
                    print("Invalid input")
                    continue

                guess = int(guess)
                if guess == secret:
                    print(f"{guesser} guessed correctly! 🎉")
                    scores[guesser] += 1
                    winner = guesser
                    break
                elif guess < secret:
                    print("Number is larger")
                else:
                    print("Number is smaller")

            if winner:
                break

            remaining -= 1
            time.sleep(0.5)
        else:
            print("Out of attempts! The setter earns a point.")
            scores[setter] += 1

        
        print("\nScoreboard:")
        for player, score in scores.items():
            print(f"{player}: {score}")

        again = input("Play another round? (yes/no): ").lower()
        if again != "yes":
            print("Game over! Final scores:")
            for player, score in scores.items():
                print(f"{player}: {score}")
            break

        round_number += 1
      
def story_mode():
    
    missions = {
        "start": {
            "text": "🚀 Mission 1: Launch from Earth — guess the launch code!",
            "next": ["moon", "mars"]
        },
        "moon": {
            "text": "🌕 Mission 2A: Land on the Moon — find the lunar coordinates!",
            "next": ["saturn", "asteroid"]
        },
        "mars": {
            "text": "🔴 Mission 2B: Explore Mars — locate the hidden colony!",
            "next": ["jupiter", "asteroid"]
        },
        "saturn": {
            "text": "🪐 Mission 3A: Orbit Saturn — align your ship with the rings!",
            "next": ["final"]
        },
        "jupiter": {
            "text": "🌌 Mission 3B: Storms of Jupiter — survive the great red storm!",
            "next": ["final"]
        },
        "asteroid": {
            "text": "☄️ Mission 3C: Asteroid Belt — dodge the cosmic debris!",
            "next": ["final"]
        },
        "final": {
            "text": "✨ Final Mission: Discover a New Star System — unlock the cosmic secret!",
            "next": []
        }
    }

    score = 0
    current = "start"

    while True:
        mission = missions[current]
        print("\n" + mission["text"])

     
        secret = random.randint(1, 10)
        attempts = 5
        remaining = attempts
        success = False

        while remaining > 0:
            guess = input(f"Enter your guess ({remaining} attempts left): ")
            if not guess.isdigit():
                print("Invalid input — enter a number.")
                continue

            guess = int(guess)
            if guess == secret:
                print("✅ Success! Mission accomplished.")
                score += 1
                success = True
                break
            elif guess < secret:
                print("🚀 Too low — your ship drifts below orbit.")
            else:
                print("☄️ Too high — you overshoot into the void.")

            remaining -= 1
            time.sleep(0.5)

        if not success:
            print("💥 Mission failed! Game over.")
            break

        if not mission["next"]:
            print("\n🌟 Story Mode Complete 🌟")
            print(f"Your final score: {score} missions completed")
            break

        print("\nChoose your next path:")
        for i, nxt in enumerate(mission["next"], 1):
            print(f"{i}. {missions[nxt]['text'].split(':')[0]}")

        choice = input("Enter choice number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(mission["next"]):
            current = mission["next"][int(choice)-1]
        else:
            print("Invalid choice, defaulting to first option.")
            current = mission["next"][0]


mode = input("Choose mode (single/two/versus/multi/storymode): ").lower()

if mode == "single":
    name = input("Enter your name: ")
    print("Welcome my friend", name, "!")
    single_player()
elif mode == "two":
    name = input("Enter your name: ")
    name = input("Enter your name: ")
    print("Welcome my friends!")
    two_player()
elif mode == "versus":
    name = input("Enter your name: ")
    name = input("Enter your name: ")
    print("Welcome my friends!")
    versus_mode()
elif mode == "multi":
    print("Welcome my friends!")
    multi_player()
elif mode == "storymode":
    print("Welcome to A small Journey")
    story_mode()
else:
    print("Invalid mode selected.")
