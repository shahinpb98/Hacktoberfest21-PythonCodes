import hashlib

import pytest

from conftest import load_script

mac = load_script("MAC.py", "mac_module")


@pytest.mark.parametrize(
    "plain, key, expected",
    [
        ("ABC", 1, "BCD"),
        ("abc", 1, "bcd"),
        ("XYZ", 3, "ABC"),
        ("Hello", 0, "Hello"),
        ("aB9", 2, "cD9"),
    ],
)
def test_encrypt(plain, key, expected):
    assert mac.encrypt(plain, key) == expected


@pytest.mark.parametrize("plain, key", [("Hello", 4), ("abcXYZ123", 13), ("Z", 25)])
def test_decrypt_is_inverse_of_encrypt(plain, key):
    assert mac.decrypt(mac.encrypt(plain, key), key) == plain


def test_encrypt_keeps_digits_untouched():
    assert mac.encrypt("2021", 7) == "2021"


def test_encrypt_wraps_around_the_alphabet():
    assert mac.encrypt("z", 1) == "a"
    assert mac.decrypt("a", 1) == "z"


def test_verify_reports_intact_message(capsys):
    msg = "hello"
    sha = hashlib.sha256(msg.encode()).hexdigest()
    key = 5

    mac.verify(mac.encrypt(msg + "xx" + sha, key), key)

    out = capsys.readouterr().out
    assert f"Message {msg} Is Not Corrupted" in out


def test_verify_reports_corrupted_message(capsys):
    key = 5
    wrong_sha = hashlib.sha256(b"other").hexdigest()

    mac.verify(mac.encrypt("hello" + "xx" + wrong_sha, key), key)

    out = capsys.readouterr().out
    assert "Is Corrupted" in out
