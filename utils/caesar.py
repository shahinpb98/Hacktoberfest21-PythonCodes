"""Helpers for shifting alphabetic characters."""

ALPHABET_SIZE = 26


def shift_char(char: str, shift: int) -> str:
    """Shift one alphabetic character while preserving its case."""
    if not char.isalpha() or len(char) != 1 or not char.isascii():
        return char
    base = ord("A") if char.isupper() else ord("a")
    return chr((ord(char) - base + shift) % ALPHABET_SIZE + base)


def shift_text(text: str, shift: int) -> str:
    """Shift every alphabetic character in text."""
    return "".join(shift_char(char, shift) for char in text)


def encrypt(text: str, key: int) -> str:
    """Encrypt text with an alphabet shift."""
    return shift_text(text, key)


def decrypt(text: str, key: int) -> str:
    """Decrypt text with an alphabet shift."""
    return shift_text(text, -key)
