"""Word-selection and masking helpers for guessing games."""

import random
from collections.abc import Iterable, Sequence


def random_word(words: Sequence[str]) -> str:
    """Choose a random word from a sequence."""
    return random.choice(words)


def mask_word(
    word: str, guessed: Iterable[str], placeholder: str = "_"
) -> str:
    """Replace unguessed letters with the placeholder."""
    guessed_letters = set(guessed)
    return "".join(char if char in guessed_letters else placeholder for char in word)


def is_solved(word: str, guessed: Iterable[str]) -> bool:
    """Return whether every letter in a word has been guessed."""
    guessed_letters = set(guessed)
    return all(char in guessed_letters for char in word)
