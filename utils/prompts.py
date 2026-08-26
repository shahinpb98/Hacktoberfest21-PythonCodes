"""Reusable validated-input prompts for the example programs."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import TypeVar

T = TypeVar("T")
DEFAULT_ERROR_MESSAGE = "Invalid input, please try again."


def prompt_number(
    prompt: str,
    *,
    cast: Callable[[str], T] = float,
    validate: Callable[[T], bool] | None = None,
    error_message: str = DEFAULT_ERROR_MESSAGE,
    input_fn: Callable[[str], str] = input,
) -> T:
    """Prompt until input can be cast and passes optional validation."""
    while True:
        try:
            value = cast(input_fn(prompt))
        except (TypeError, ValueError):
            print(error_message)
            continue
        if validate is not None and not validate(value):
            print(error_message)
            continue
        return value


def prompt_int(
    prompt: str,
    *,
    validate: Callable[[int], bool] | None = None,
    input_fn: Callable[[str], str] = input,
) -> int:
    """Prompt until a valid integer is entered."""
    return prompt_number(prompt, cast=int, validate=validate, input_fn=input_fn)


def prompt_float(
    prompt: str,
    *,
    validate: Callable[[float], bool] | None = None,
    input_fn: Callable[[str], str] = input,
) -> float:
    """Prompt until a valid floating-point number is entered."""
    return prompt_number(prompt, cast=float, validate=validate, input_fn=input_fn)


def prompt_choice(
    prompt: str,
    choices: Sequence[str],
    *,
    input_fn: Callable[[str], str] = input,
) -> str:
    """Prompt until the response matches one of the supplied choices."""
    normalized = {choice.lower(): choice for choice in choices}
    while True:
        response = input_fn(prompt).strip().lower()
        if response in normalized:
            return normalized[response]
        print(DEFAULT_ERROR_MESSAGE)


def prompt_yes_no(
    prompt: str,
    *,
    input_fn: Callable[[str], str] = input,
) -> bool:
    """Prompt for a case-insensitive yes or no answer."""
    while True:
        response = input_fn(prompt).strip().lower()
        if response in ("y", "yes"):
            return True
        if response in ("n", "no"):
            return False
        print(DEFAULT_ERROR_MESSAGE)


def prompt_letter(
    prompt: str,
    *,
    input_fn: Callable[[str], str] = input,
) -> str:
    """Prompt until exactly one ASCII alphabetic character is entered."""
    while True:
        response = input_fn(prompt).strip().lower()
        if len(response) == 1 and response.isascii() and response.isalpha():
            return response
        print(DEFAULT_ERROR_MESSAGE)
