from utils.prompts import (
    prompt_choice,
    prompt_float,
    prompt_int,
    prompt_letter,
    prompt_yes_no,
)


def test_numeric_prompts_reprompt():
    values = iter(["bad", "-1", "3"])
    assert prompt_int("number: ", validate=lambda value: value > 0, input_fn=lambda _: next(values)) == 3

    floats = iter(["nope", "2.5"])
    assert prompt_float("float: ", input_fn=lambda _: next(floats)) == 2.5


def test_choice_and_yes_no_prompts():
    choices = iter(["maybe", "H"])
    assert prompt_choice("choice: ", ("h", "s"), input_fn=lambda _: next(choices)) == "h"
    assert prompt_yes_no("again: ", input_fn=lambda _: "YeS") is True
    assert prompt_yes_no("again: ", input_fn=lambda _: "n") is False


def test_letter_prompt_rejects_invalid_input():
    values = iter(["", "ab", "7", "A"])
    assert prompt_letter("letter: ", input_fn=lambda _: next(values)) == "a"
