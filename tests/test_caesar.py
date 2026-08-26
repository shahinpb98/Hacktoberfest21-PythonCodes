from utils.caesar import decrypt, encrypt, shift_char


def test_caesar_round_trip_and_case():
    text = "Hello, World! 123"
    assert decrypt(encrypt(text, 7), 7) == text
    assert shift_char("Z", 1) == "A"
    assert shift_char("z", 1) == "a"


def test_caesar_preserves_non_alphabetic_characters():
    assert encrypt("A 1-!", 1) == "B 1-!"
