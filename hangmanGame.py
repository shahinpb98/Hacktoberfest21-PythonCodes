"""Play a simple hangman game."""

from utils.prompts import prompt_int, prompt_letter, prompt_yes_no
from utils.wordgames import is_solved, mask_word, random_word


LIVES_BY_LEVEL = {1: 9, 2: 7, 3: 5}
WORDS = [
    "cushion",
    "refrigerator",
    "tennis",
    "badminton",
    "speaker",
    "country",
    "curtain",
    "animal",
    "movie",
    "penguin",
    "hamster",
    "omnivore",
    "alien",
    "bullet",
    "field",
    "travel",
    "huge",
    "destroy",
    "pastry",
]


def lives_for_level(level: int) -> int:
    """Return the number of lives associated with a difficulty level."""
    return LIVES_BY_LEVEL[level]


def choose_level() -> int:
    """Prompt for a supported difficulty level."""
    return prompt_int(
        "\nEnter dififculty level ( 1  |  2  |  3) : ",
        validate=lambda value: value in LIVES_BY_LEVEL,
    )


def finish_round(word: str, won: bool) -> bool:
    """Print the round result and ask whether to play again."""
    if won:
        print("\ncongratulations you won !")
        print(list(word))
    else:
        print("\nyou lost better luck next time !")
        print("the correct word is", word)
    return prompt_yes_no("Do you want to play again ?")


def play_round(level: int) -> bool:
    """Play one round and return whether the player wants another."""
    word = random_word(WORDS)
    guessed = set()
    lives = lives_for_level(level)

    print(lives, "lives remaining ")
    print(list(mask_word(word, guessed, placeholder=" ")))

    while lives:
        guess = prompt_letter("Enter a letter: ")
        if guess not in word:
            lives -= 1

        guessed.add(guess)
        print(lives, "lives remaining")
        print(list(mask_word(word, guessed, placeholder=" ")))

        if is_solved(word, guessed):
            return finish_round(word, True)
        if lives == 0:
            return finish_round(word, False)

    return False


name = input("Enter your name: ")
print("welcome", name, "let's play hangman!!!\n")
level = choose_level()
print(" ")

while True:
    if not play_round(level):
        break
    level = choose_level()
    print(" ")