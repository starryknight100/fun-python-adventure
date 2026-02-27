import random

rooms = {
    "start": {"desc": "You are in a dimly lit cave. Passages lead left and right.", "choices": {"left": "monster", "right": "treasure"}},
    "monster": {"desc": "A wild monster appears!", "choices": {}},
    "treasure": {"desc": "You found a treasure chest!", "choices": {}}
}


def slow_print(text):
    for char in text:
        print(char, end="", flush=True)
    print("\n")


def start_game():
    current = "start"
    slow_print("Welcome to the Cave Adventure!")

    while True:
        room = rooms[current]
        slow_print(room["desc"])

        if current == "monster":
            if random.choice([True, False]):
                slow_print("You defeated the monster! You win!")
            else:
                slow_print("The monster defeated you. Game over.")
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
