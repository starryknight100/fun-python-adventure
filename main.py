import os
import random
import sys

rooms = {
    "start": {"desc": "You are in a dimly lit cave. Passages lead left and right.", "choices": {"left": "monster", "right": "treasure"}},
    "monster": {"desc": "A wild monster appears!", "choices": {}},
    "treasure": {"desc": "You found a treasure chest!", "choices": {}}
}

DIFFICULTY_MONSTER_WIN_CHANCE = {
    "easy": 0.8,
    "normal": 0.5,
    "hard": 0.3,
}


def slow_print(text):
    for char in text:
        print(char, end="", flush=True)
    print("\n")


def load_dotenv(path=".env"):
    if not os.path.exists(path):
        return

    with open(path, "r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


def get_game_config():
    load_dotenv()

    required = ["PLAYER_NAME", "ADVENTURE_DIFFICULTY", "STARTING_HEALTH"]
    missing = [key for key in required if not os.environ.get(key)]
    if missing:
        slow_print(
            "Missing required configuration: "
            + ", ".join(missing)
            + ". Set environment variables or create a .env file."
        )
        sys.exit(1)

    difficulty = os.environ["ADVENTURE_DIFFICULTY"].strip().lower()
    if difficulty not in DIFFICULTY_MONSTER_WIN_CHANCE:
        slow_print("ADVENTURE_DIFFICULTY must be one of: easy, normal, hard.")
        sys.exit(1)

    try:
        health = int(os.environ["STARTING_HEALTH"])
        if health <= 0:
            raise ValueError
    except ValueError:
        slow_print("STARTING_HEALTH must be a positive integer.")
        sys.exit(1)

    return {
        "player_name": os.environ["PLAYER_NAME"].strip(),
        "difficulty": difficulty,
        "starting_health": health,
    }


def start_game():
    config = get_game_config()
    current = "start"
    slow_print(
        f"Welcome to the Cave Adventure, {config['player_name']}! "
        f"(difficulty: {config['difficulty']}, health: {config['starting_health']})"
    )

    while True:
        room = rooms[current]
        slow_print(room["desc"])

        if current == "monster":
            if random.random() < DIFFICULTY_MONSTER_WIN_CHANCE[config["difficulty"]]:
                slow_print("You defeated the monster! You win!")
            else:
                slow_print(
                    f"The monster defeated you. Game over. "
                    f"You had {config['starting_health']} health."
                )
            break

        if current == "treasure":
            slow_print("You open the chest and claim your riches. You win!")
            break

        choice = input("Do you go left or right? ").strip().lower()
        if choice in room["choices"]:
            current = room["choices"][choice]
        else:
            slow_print("Invalid choice. Try again.")


if __name__ == "__main__":
    start_game()
