import pytest

from conftest import load_script

cipher = load_script("c-cipher-encryption.py")


@pytest.mark.parametrize(
    "text, shift, expected",
    [
        ("abc", 4, "efg"),
        ("ABC", 4, "EFG"),
        ("xyz", 4, "bcd"),
        ("XYZ", 4, "BCD"),
        ("hello", 0, "hello"),
        ("", 3, ""),
    ],
)
def test_encrypt(text, shift, expected):
    assert cipher.encrypt(text, shift) == expected


@pytest.mark.parametrize("text", ["attackatdawn", "HELLOWORLD", "MixedCase"])
def test_encrypt_is_reversible_with_the_complementary_shift(text):
    shift = 7
    assert cipher.encrypt(cipher.encrypt(text, shift), 26 - shift) == text


def test_encrypt_with_shift_of_26_is_identity():
    assert cipher.encrypt("Hacktoberfest", 26) == "Hacktoberfest"


def test_encrypt_preserves_length_and_letter_case():
    result = cipher.encrypt("HacktoberFest", 9)
    assert len(result) == len("HacktoberFest")
    assert [c.isupper() for c in result] == [c.isupper() for c in "HacktoberFest"]
